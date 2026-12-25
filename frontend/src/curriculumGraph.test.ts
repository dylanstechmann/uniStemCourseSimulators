import { describe, expect, it } from "vitest";
import {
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
