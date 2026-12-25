import { afterEach, describe, expect, it, vi } from "vitest";
import {
  FALLBACK_MISSION_TRACK_IDS,
  PINNED_TRACKS_STORAGE_KEY,
  getDownstreamUnlocks,
  getTrackCourseIds,
  getTrackGroup,
  getTrackStages,
  getTracksForCourse,
  isPrerequisitesEnrolled,
  parsePinnedTrackIds,
  readPinnedTrackIds,
  subscribePinnedTrackChanges,
  togglePinnedTrackId,
  writePinnedTrackIds,
} from "./curriculumGraph";
import type { CurriculumMap, CurriculumNode, DegreeTrack } from "./types";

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

afterEach(() => {
  vi.restoreAllMocks();
  try {
    window.localStorage.clear();
  } catch {
    // Ignore storage restriction during cleanup.
  }
});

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

describe("pinned target tracks localStorage persistence", () => {
  it("reads, writes, deduplicates, toggles, and handles corrupt JSON or denied storage safely", () => {
    expect(readPinnedTrackIds()).toEqual([]);

    expect(writePinnedTrackIds(["track-a", "track-b", "track-a", "  "])).toBe(
      true,
    );
    expect(window.localStorage.getItem(PINNED_TRACKS_STORAGE_KEY)).toBe(
      JSON.stringify(["track-a", "track-b"]),
    );
    expect(readPinnedTrackIds()).toEqual(["track-a", "track-b"]);

    const initial = ["track-a"];
    const added = togglePinnedTrackId(initial, "track-b");
    expect(added).toEqual(["track-a", "track-b"]);
    expect(initial).toEqual(["track-a"]);
    expect(togglePinnedTrackId(added, "track-a")).toEqual(["track-b"]);

    // Corrupt JSON and non-array payloads recover cleanly
    expect(parsePinnedTrackIds("{not-json")).toEqual([]);
    expect(parsePinnedTrackIds('{"id":"track-a"}')).toEqual([]);
    expect(
      parsePinnedTrackIds('[123, null, "", " track-x ", "track-x"]'),
    ).toEqual(["track-x"]);
    window.localStorage.setItem(PINNED_TRACKS_STORAGE_KEY, "{broken");
    expect(readPinnedTrackIds()).toEqual([]);

    // Restricted / throwing storage never throws
    vi.spyOn(Storage.prototype, "getItem").mockImplementation(() => {
      throw new DOMException("Denied", "SecurityError");
    });
    vi.spyOn(Storage.prototype, "setItem").mockImplementation(() => {
      throw new DOMException("Denied", "SecurityError");
    });
    expect(readPinnedTrackIds()).toEqual([]);
    expect(writePinnedTrackIds(["track-a"])).toBe(false);
  });

  it("synchronizes pinned tracks across tabs via storage events", () => {
    const onChange = vi.fn();
    const unsubscribe = subscribePinnedTrackChanges(onChange);

    // Unrelated key is ignored
    window.dispatchEvent(
      new StorageEvent("storage", {
        key: "other-key",
        newValue: '["track-z"]',
      }),
    );
    expect(onChange).not.toHaveBeenCalled();

    // Matching key updates subscribers
    window.dispatchEvent(
      new StorageEvent("storage", {
        key: PINNED_TRACKS_STORAGE_KEY,
        newValue: JSON.stringify(["track-a", "track-b"]),
      }),
    );
    expect(onChange).toHaveBeenLastCalledWith(["track-a", "track-b"]);

    // Storage clear (key: null) re-reads localStorage
    window.localStorage.clear();
    window.dispatchEvent(new StorageEvent("storage", { key: null }));
    expect(onChange).toHaveBeenLastCalledWith([]);

    unsubscribe();
  });
});
