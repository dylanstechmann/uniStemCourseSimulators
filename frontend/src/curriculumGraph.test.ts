import { describe, expect, it } from "vitest";
import {
  computePrerequisiteClosure,
  FALLBACK_MISSION_TRACK_IDS,
  getDownstreamUnlocks,
  getTrackCourseIds,
  getTrackGroup,
  getTrackStages,
  getTracksForCourse,
  isAuthoredCurriculumNode,
  isPrerequisitesEnrolled,
} from "./curriculumGraph";
import type {
  CourseSummary,
  CurriculumMap,
  CurriculumNode,
  DegreeTrack,
} from "./types";

function makeNode(
  overrides: Partial<CurriculumNode> & Pick<CurriculumNode, "id" | "title">,
): CurriculumNode {
  return {
    domain: "Life sciences",
    level: "Year 1",
    maturity: "partial",
    description: "Fixture node.",
    prerequisites: {
      course_ids: [],
      recommended_course_ids: [],
      concurrent_course_ids: [],
      knowledge: [],
      statement: "",
    },
    package_id: overrides.id,
    related_package_ids: [],
    relation_note: null,
    ...overrides,
  };
}

function makeTrack(
  overrides: Partial<DegreeTrack> & Pick<DegreeTrack, "id" | "title">,
): DegreeTrack {
  return {
    goal: "Test goal.",
    non_credential_disclaimer: "Self-study planning track only.",
    foundation_course_ids: [],
    core_course_ids: [],
    advanced_or_queued_course_ids: [],
    hands_on_projects: [],
    ...overrides,
  };
}

describe("curriculumGraph track classification and stage helpers", () => {
  it("classifies tracks using explicit track_group first and falls back to the 4 mission track IDs", () => {
    expect(FALLBACK_MISSION_TRACK_IDS.size).toBe(4);
    for (const missionId of FALLBACK_MISSION_TRACK_IDS) {
      expect(
        getTrackGroup(makeTrack({ id: missionId, title: "Mission Track" })),
      ).toBe("mission");
    }
    expect(
      getTrackGroup(
        makeTrack({
          id: "track-electrical-computer-engineering",
          title: "Electrical & Computer Engineering",
        }),
      ),
    ).toBe("discipline");

    // Explicit track_group takes precedence over ID fallback in both directions
    expect(
      getTrackGroup(
        makeTrack({
          id: "track-custom-mission",
          title: "Custom Mission",
          track_group: "mission",
        }),
      ),
    ).toBe("mission");
    expect(
      getTrackGroup(
        makeTrack({
          id: "track-autonomous-labs-robotics",
          title: "Overridden Discipline",
          track_group: "discipline",
        }),
      ),
    ).toBe("discipline");
  });

  it("returns ordered stages and deduplicated course IDs across stages", () => {
    const track = makeTrack({
      id: "track-test",
      title: "Test Track",
      foundation_course_ids: ["cell-biology", "calculus-1"],
      core_course_ids: ["biophysics", "cell-biology"],
      advanced_or_queued_course_ids: ["biomaterials", "biophysics"],
    });

    expect(getTrackStages(track)).toEqual([
      { stage: "Foundation", ids: ["cell-biology", "calculus-1"] },
      { stage: "Core", ids: ["biophysics", "cell-biology"] },
      { stage: "Advanced", ids: ["biomaterials", "biophysics"] },
    ]);
    expect(getTrackCourseIds(track)).toEqual([
      "cell-biology",
      "calculus-1",
      "biophysics",
      "biomaterials",
    ]);
  });

  it("finds all tracks containing a course along with its stage", () => {
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        makeTrack({
          id: "t1",
          title: "Foundation Track",
          foundation_course_ids: ["cell-biology"],
        }),
        makeTrack({
          id: "t2",
          title: "Core Track",
          core_course_ids: ["cell-biology"],
        }),
        makeTrack({
          id: "t3",
          title: "Advanced Track",
          advanced_or_queued_course_ids: ["cell-biology"],
        }),
        makeTrack({
          id: "t4",
          title: "Unrelated Track",
          core_course_ids: ["circuits"],
        }),
      ],
    };

    const matches = getTracksForCourse(curriculum, "cell-biology");
    expect(matches.map((m) => ({ id: m.track.id, stage: m.stage }))).toEqual([
      { id: "t1", stage: "Foundation" },
      { id: "t2", stage: "Core" },
      { id: "t3", stage: "Advanced" },
    ]);
    expect(getTracksForCourse(null, "cell-biology")).toEqual([]);
    expect(getTracksForCourse(undefined, "cell-biology")).toEqual([]);
  });
});

describe("isAuthoredCurriculumNode", () => {
  it("recognizes authored curriculum nodes and falls back to courseSummary when node is missing", () => {
    expect(
      isAuthoredCurriculumNode(
        makeNode({
          id: "cell-biology",
          title: "Cell Biology",
          package_id: "cell-biology",
          maturity: "partial",
        }),
      ),
    ).toBe(true);
    expect(
      isAuthoredCurriculumNode(
        makeNode({
          id: "outlined-node",
          title: "Outlined Node",
          package_id: null,
          maturity: "outlined",
        }),
      ),
    ).toBe(true);
    expect(
      isAuthoredCurriculumNode(
        makeNode({
          id: "queued-node",
          title: "Queued Node",
          package_id: null,
          maturity: "catalog-only",
        }),
      ),
    ).toBe(false);

    const partialSummary: CourseSummary = {
      id: "cell-biology",
      title: "Cell Biology",
      description: "Desc",
      domain: "Life sciences",
      level: "Year 1",
      maturity: "partial",
      version: "0.1.0",
      lesson_count: 1,
      limitations: [],
    };
    const catalogOnlySummary: CourseSummary = {
      ...partialSummary,
      id: "queued",
      maturity: "catalog-only",
    };

    expect(isAuthoredCurriculumNode(undefined, partialSummary)).toBe(true);
    expect(isAuthoredCurriculumNode(undefined, catalogOnlySummary)).toBe(false);
    expect(isAuthoredCurriculumNode(undefined, undefined)).toBe(false);
  });
});

describe("getDownstreamUnlocks and isPrerequisitesEnrolled", () => {
  it("computes alphabetically sorted requiredBy and recommendedBy authored nodes while excluding catalog-only and duplicates", () => {
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Unlock graph test.",
      nodes: [
        makeNode({
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          prerequisites: {
            course_ids: ["cell-biology"],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "Self-loop should be ignored.",
          },
        }),
        makeNode({
          id: "molecular-biology",
          title: "Molecular Biology",
          prerequisites: {
            course_ids: ["cell-biology"],
            recommended_course_ids: ["cell-biology"],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
        }),
        makeNode({
          id: "biomaterials",
          title: "Biomaterials & Polymer Scaffolds",
          prerequisites: {
            course_ids: ["cell-biology", "organic-chemistry"],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
        }),
        makeNode({
          id: "systems-bio",
          title: "Systems Biology",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: ["cell-biology"],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
        }),
        makeNode({
          id: "biophysics",
          title: "Biophysics",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: ["cell-biology"],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
        }),
        makeNode({
          id: "queued-capstone",
          title: "Queued Tissue Engineering",
          maturity: "catalog-only",
          package_id: null,
          prerequisites: {
            course_ids: ["cell-biology"],
            recommended_course_ids: ["cell-biology"],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
        }),
      ],
      pathways: [],
      alignment_maps: [],
    };

    const unlocks = getDownstreamUnlocks(curriculum, "cell-biology");
    expect(unlocks.requiredBy.map((n) => n.id)).toEqual([
      "biomaterials",
      "molecular-biology",
    ]);
    expect(unlocks.recommendedBy.map((n) => n.id)).toEqual([
      "biophysics",
      "systems-bio",
    ]);
    expect(getDownstreamUnlocks(null, "cell-biology")).toEqual({
      requiredBy: [],
      recommendedBy: [],
    });
  });

  it("checks prerequisite enrollment readiness safely", () => {
    const node = makeNode({
      id: "biomaterials",
      title: "Biomaterials",
      prerequisites: {
        course_ids: ["cell-biology", "organic-chemistry"],
        recommended_course_ids: ["biophysics"],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
    });

    expect(isPrerequisitesEnrolled(undefined, new Set())).toBe(true);
    expect(isPrerequisitesEnrolled(node, new Set(["cell-biology"]))).toBe(
      false,
    );
    expect(
      isPrerequisitesEnrolled(
        node,
        new Set(["cell-biology", "organic-chemistry"]),
      ),
    ).toBe(true);
  });
});

describe("computePrerequisiteClosure", () => {
  const withPrereqs = (id: string, title: string, prereqs: string[]) =>
    makeNode({
      id,
      title,
      prerequisites: {
        course_ids: prereqs,
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
    });

  it("returns empty array for root courses with 0 prerequisites or unknown course IDs", () => {
    const nodes = [withPrereqs("calc-1", "Calculus I", [])];
    expect(computePrerequisiteClosure("calc-1", nodes)).toEqual([]);
    expect(computePrerequisiteClosure("missing-course", nodes)).toEqual([]);
    expect(computePrerequisiteClosure("calc-1", [])).toEqual([]);
  });

  it("orders deep multi-tier chains with highest-depth foundations first down to depth 1", () => {
    const nodes = [
      withPrereqs("tier-4", "Algebra", []),
      withPrereqs("tier-3", "Calculus I", ["tier-4"]),
      withPrereqs("tier-2", "Differential Equations", ["tier-3"]),
      withPrereqs("tier-1", "Control Theory", ["tier-2"]),
      withPrereqs("target", "Autonomous Robotics", ["tier-1"]),
    ];

    expect(computePrerequisiteClosure("target", nodes)).toEqual([
      { depth: 4, courseIds: ["tier-4"] },
      { depth: 3, courseIds: ["tier-3"] },
      { depth: 2, courseIds: ["tier-2"] },
      { depth: 1, courseIds: ["tier-1"] },
    ]);
  });

  it("deduplicates diamond DAG ancestors at their deepest distance tier and preserves catalog order within tiers", () => {
    // Catalog order puts shared-base first, then mid-b before mid-a to prove catalog order (not alphabetical)
    const nodes = [
      withPrereqs("shared-base", "Linear Algebra", []),
      withPrereqs("mid-b", "Signals", ["shared-base"]),
      withPrereqs("mid-a", "Circuits", ["shared-base"]),
      withPrereqs("bridge", "Embedded Control", ["mid-a"]),
      withPrereqs("capstone", "Autonomous Lab", [
        "shared-base",
        "mid-b",
        "bridge",
      ]),
    ];

    // shared-base has paths of length 1 (direct), 2 (via mid-b), and 3 (via bridge -> mid-a -> shared-base)
    expect(computePrerequisiteClosure("capstone", nodes)).toEqual([
      { depth: 3, courseIds: ["shared-base"] },
      { depth: 2, courseIds: ["mid-a"] },
      { depth: 1, courseIds: ["mid-b", "bridge"] },
    ]);
  });

  it("terminates safely on direct self-loops, cycles back to target, and ancestor cycles", () => {
    const cyclicNodes = [
      withPrereqs("alpha", "Alpha", ["beta", "alpha"]),
      withPrereqs("beta", "Beta", ["gamma"]),
      withPrereqs("gamma", "Gamma", ["beta", "alpha"]),
      withPrereqs("delta", "Delta", ["beta"]),
    ];

    // Target cycle alpha -> beta -> gamma -> alpha (excluding alpha itself)
    expect(computePrerequisiteClosure("alpha", cyclicNodes)).toEqual([
      { depth: 2, courseIds: ["gamma"] },
      { depth: 1, courseIds: ["beta"] },
    ]);

    // Ancestor cycle delta -> beta <-> gamma (plus back-edge gamma -> alpha -> beta)
    expect(computePrerequisiteClosure("delta", cyclicNodes)).toEqual([
      { depth: 3, courseIds: ["alpha"] },
      { depth: 2, courseIds: ["gamma"] },
      { depth: 1, courseIds: ["beta"] },
    ]);
  });

  it("never inverts acyclic foundations downstream of prerequisite cycles ahead of nodes that depend on them", () => {
    // Regression graph 1: C -> [A, D], A -> [B], B -> [A, D], D -> []
    const graph1 = [
      withPrereqs("d", "Foundation D", []),
      withPrereqs("b", "Intermediate B", ["a", "d"]),
      withPrereqs("a", "Immediate A", ["b"]),
      withPrereqs("c", "Target C", ["a", "d"]),
    ];
    expect(computePrerequisiteClosure("c", graph1)).toEqual([
      { depth: 3, courseIds: ["d"] },
      { depth: 2, courseIds: ["b"] },
      { depth: 1, courseIds: ["a"] },
    ]);

    // Same ordering invariant even when D appears before A on C's prerequisite list
    const graph1Reversed = [
      withPrereqs("d", "Foundation D", []),
      withPrereqs("b", "Intermediate B", ["a", "d"]),
      withPrereqs("a", "Immediate A", ["b"]),
      withPrereqs("c", "Target C", ["d", "a"]),
    ];
    expect(computePrerequisiteClosure("c", graph1Reversed)).toEqual([
      { depth: 3, courseIds: ["d"] },
      { depth: 2, courseIds: ["b"] },
      { depth: 1, courseIds: ["a"] },
    ]);

    // Regression graph 2: C -> [A, X], X -> [Y], Y -> [Z], Z -> [A], A -> [B], B -> [A, D], D -> []
    const graph2 = [
      withPrereqs("d", "Foundation D", []),
      withPrereqs("b", "Cycle Node B", ["a", "d"]),
      withPrereqs("a", "Cycle Node A", ["b"]),
      withPrereqs("z", "Chain Node Z", ["a"]),
      withPrereqs("y", "Chain Node Y", ["z"]),
      withPrereqs("x", "Chain Node X", ["y"]),
      withPrereqs("c", "Target C", ["a", "x"]),
    ];
    const tiers2 = computePrerequisiteClosure("c", graph2);
    const depthByCourse = new Map<string, number>();
    for (const tier of tiers2) {
      for (const id of tier.courseIds) {
        depthByCourse.set(id, tier.depth);
      }
    }
    expect(depthByCourse.get("d")!).toBeGreaterThan(depthByCourse.get("b")!);
    expect(depthByCourse.get("b")!).toBeGreaterThan(depthByCourse.get("a")!);
    expect(tiers2).toEqual([
      { depth: 6, courseIds: ["d"] },
      { depth: 5, courseIds: ["b"] },
      { depth: 4, courseIds: ["a"] },
      { depth: 3, courseIds: ["z"] },
      { depth: 2, courseIds: ["y"] },
      { depth: 1, courseIds: ["x"] },
    ]);
  });

  it("ignores dangling or unknown prerequisite IDs and duplicate prerequisite entries cleanly", () => {
    const nodes = [
      withPrereqs("foundation", "General Chemistry", ["ghost-0"]),
      withPrereqs("organic", "Organic Chemistry", [
        "foundation",
        "foundation",
        "ghost-1",
      ]),
      withPrereqs("biochem", "Biochemistry", ["organic", "ghost-2", "organic"]),
    ];

    expect(computePrerequisiteClosure("biochem", nodes)).toEqual([
      { depth: 2, courseIds: ["foundation"] },
      { depth: 1, courseIds: ["organic"] },
    ]);
  });
});
