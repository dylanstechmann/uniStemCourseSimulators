import { afterEach, describe, expect, it, vi } from "vitest";
import type { BenchProtocolMeta } from "./benchCatalog";
import type { StudyTool } from "./studyTools";
import {
  buildTrackStudyPlanMarkdown,
  downloadTrackStudyPlanMarkdown,
} from "./trackExport";
import type { CurriculumNode, DegreeTrack } from "./types";

const sampleNodes = new Map<string, CurriculumNode>([
  [
    "cell-biology",
    {
      id: "cell-biology",
      title: "Foundations of Cell and Molecular Biology",
      domain: "Life sciences",
      level: "Year 1",
      maturity: "partial",
      description: "Cell experiments.",
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: ["High-school biology"],
        statement: "Introductory preparation.",
      },
      package_id: "cell-biology",
      related_package_ids: [],
      relation_note: null,
    },
  ],
  [
    "biomaterials",
    {
      id: "biomaterials",
      title: "Biomaterials & Polymer Scaffolds",
      domain: "Bioengineering",
      level: "Year 3",
      maturity: "partial",
      description: "Scaffold selection and mechanical testing.",
      prerequisites: {
        course_ids: ["cell-biology"],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "Requires cell biology.",
      },
      package_id: "biomaterials",
      related_package_ids: [],
      relation_note: null,
    },
  ],
  [
    "tissue-engineering-bioprinting",
    {
      id: "tissue-engineering-bioprinting",
      title: "Tissue Engineering & Bioprinting",
      domain: "Bioengineering",
      level: "Year 4",
      maturity: "catalog-only",
      description: "Extrusion bioprinting capstone.",
      prerequisites: {
        course_ids: ["cell-biology", "biomaterials"],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "Requires biomaterials.",
      },
      package_id: null,
      related_package_ids: ["biomaterials"],
      relation_note: null,
    },
  ],
]);

const sampleTrack: DegreeTrack = {
  id: "track-regen",
  title: "Regenerative Medicine & Bioengineering",
  goal: "Connect cell biology, biomaterials, and open-source biofabrication workflows.",
  non_credential_disclaimer:
    "Self-study planning track only; not an academic degree or transferable credit.",
  foundation_course_ids: ["cell-biology"],
  core_course_ids: ["biomaterials"],
  advanced_or_queued_course_ids: ["tissue-engineering-bioprinting"],
  hands_on_projects: [
    {
      id: "open-bioprinter-extruder",
      title: "Open-Source Syringe Extruder Bench Rig",
      summary:
        "Repurpose commodity stepper motors for hydrogel extrusion tests.",
      cost_and_sourcing_focus: "Open-hardware BOM under $150.",
      course_ids: ["biomaterials", "tissue-engineering-bioprinting"],
    },
  ],
};

const sampleStudyTools: Pick<
  StudyTool,
  "id" | "title" | "description" | "courseIds"
>[] = [
  {
    id: "scaffold-porosity-modulus",
    title: "Scaffold porosity & Gibson-Ashby modulus",
    description: "Estimate porous scaffold stiffness and permeability.",
    courseIds: ["biomaterials"],
  },
  {
    id: "rc",
    title: "RC charging and discharging",
    description: "Unrelated electronics calculator.",
    courseIds: ["circuits"],
  },
];

const sampleBenchProtocols: Pick<
  BenchProtocolMeta,
  "id" | "title" | "courseIds"
>[] = [
  {
    id: "hemocytometer-cell-count-viability",
    title: "Hemocytometer cell count and trypan-blue viability",
    courseIds: ["cell-biology"],
  },
  {
    id: "electronic-bench-power-and-opamp-triage",
    title: "Dual-rail bench PSU bring-up",
    courseIds: ["circuits"],
  },
];

describe("buildTrackStudyPlanMarkdown", () => {
  it("renders checkboxes, disclaimer, enrollment summary, prerequisites, linked tools, bench labs, and hands-on projects", () => {
    const markdown = buildTrackStudyPlanMarkdown({
      track: sampleTrack,
      nodesById: sampleNodes,
      enrolledCourseIds: new Set(["cell-biology"]),
      studyTools: sampleStudyTools,
      benchProtocols: sampleBenchProtocols,
    });

    expect(markdown).toContain(
      "# Regenerative Medicine & Bioengineering — Self-Study Plan",
    );
    expect(markdown).toContain(
      "> **Self-study notice:** Self-study planning track only; not an academic degree or transferable credit.",
    );
    expect(markdown).toContain(
      "- **Goal:** Connect cell biology, biomaterials, and open-source biofabrication workflows.",
    );
    expect(markdown).toContain(
      "- **Enrollment progress:** 1 of 3 courses enrolled",
    );

    expect(markdown).toContain("## Foundation");
    expect(markdown).toContain(
      "- [x] Foundations of Cell and Molecular Biology (cell-biology · Life sciences · Year 1)",
    );
    expect(markdown).not.toContain(
      "Foundations of Cell and Molecular Biology (cell-biology · Life sciences · Year 1) — Prerequisites:",
    );

    expect(markdown).toContain("## Core");
    expect(markdown).toContain(
      "- [ ] Biomaterials & Polymer Scaffolds (biomaterials · Bioengineering · Year 3) — Prerequisites: Foundations of Cell and Molecular Biology",
    );

    expect(markdown).toContain("## Advanced");
    expect(markdown).toContain(
      "- [ ] Tissue Engineering & Bioprinting (tissue-engineering-bioprinting · Bioengineering · Year 4) — Prerequisites: Foundations of Cell and Molecular Biology, Biomaterials & Polymer Scaffolds",
    );

    expect(markdown).toContain("## Linked Study Tools");
    expect(markdown).toContain(
      "- Scaffold porosity & Gibson-Ashby modulus (`scaffold-porosity-modulus`) — Estimate porous scaffold stiffness and permeability.",
    );
    expect(markdown).not.toContain("RC charging and discharging");

    expect(markdown).toContain("## Linked Bench Practice Labs");
    expect(markdown).toContain(
      "- Hemocytometer cell count and trypan-blue viability (`hemocytometer-cell-count-viability`)",
    );
    expect(markdown).not.toContain("Dual-rail bench PSU bring-up");

    expect(markdown).toContain(
      "## Open-Source & Cost-Reducing Hands-On Projects",
    );
    expect(markdown).toContain("### Open-Source Syringe Extruder Bench Rig");
    expect(markdown).toContain(
      "Repurpose commodity stepper motors for hydrogel extrusion tests.",
    );
    expect(markdown).toContain(
      "- **Cost & sourcing focus:** Open-hardware BOM under $150.",
    );
    expect(markdown).toContain(
      "- **Linked courses:** Biomaterials & Polymer Scaffolds, Tissue Engineering & Bioprinting",
    );
    expect(markdown.endsWith("\n")).toBe(true);
  });

  it("handles array enrolledCourseIds, missing nodes, and empty optional sections deterministically", () => {
    const emptyTrack: DegreeTrack = {
      id: "track-minimal",
      title: "Minimal Planning Track",
      goal: "Verify empty-section handling.",
      non_credential_disclaimer: "",
      foundation_course_ids: ["unknown-course"],
      core_course_ids: [],
      advanced_or_queued_course_ids: [],
      hands_on_projects: [],
    };

    const markdown = buildTrackStudyPlanMarkdown({
      track: emptyTrack,
      nodesById: new Map(),
      enrolledCourseIds: ["unknown-course"],
      studyTools: [],
      benchProtocols: [],
    });

    expect(markdown).toContain(
      "> **Self-study notice:** Self-study planning track only; not an academic degree, certificate, or transferable credit.",
    );
    expect(markdown).toContain(
      "- **Enrollment progress:** 1 of 1 courses enrolled",
    );
    expect(markdown).toContain("- [x] unknown-course (unknown-course)");
    expect(markdown).toContain("- _No courses listed in this stage._");
    expect(markdown).toContain("- _No linked study tools._");
    expect(markdown).toContain("- _No linked bench practice labs._");
    expect(markdown).toContain("- _No hands-on projects listed._");
  });
});

describe("downloadTrackStudyPlanMarkdown", () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  it("creates a Markdown Blob, triggers anchor download for <track.id>-study-plan.md, revokes object URL, and returns true", () => {
    const createObjectURL = vi.fn(() => "blob:study-plan-test");
    const revokeObjectURL = vi.fn();
    const clickSpy = vi
      .spyOn(HTMLAnchorElement.prototype, "click")
      .mockImplementation(() => {});

    const originalCreate = URL.createObjectURL;
    const originalRevoke = URL.revokeObjectURL;
    Object.defineProperty(URL, "createObjectURL", {
      configurable: true,
      value: createObjectURL,
    });
    Object.defineProperty(URL, "revokeObjectURL", {
      configurable: true,
      value: revokeObjectURL,
    });

    let capturedAnchor: HTMLAnchorElement | null = null;
    const appendSpy = vi
      .spyOn(document.body, "append")
      .mockImplementation((...nodes) => {
        for (const node of nodes) {
          if (node instanceof HTMLAnchorElement) {
            capturedAnchor = node;
          }
        }
      });

    try {
      const ok = downloadTrackStudyPlanMarkdown(
        { id: "track-regen" },
        "# Test Plan\n",
      );
      expect(ok).toBe(true);
      expect(createObjectURL).toHaveBeenCalledTimes(1);
      const blobArg = (createObjectURL.mock.calls[0] as unknown[])[0];
      expect(blobArg).toBeInstanceOf(Blob);
      expect((blobArg as Blob).type).toBe("text/markdown;charset=utf-8");
      expect(appendSpy).toHaveBeenCalledTimes(1);
      expect(capturedAnchor).not.toBeNull();
      expect(capturedAnchor!.getAttribute("href")).toBe("blob:study-plan-test");
      expect(capturedAnchor!.download).toBe("track-regen-study-plan.md");
      expect(clickSpy).toHaveBeenCalledTimes(1);
      expect(revokeObjectURL).toHaveBeenCalledWith("blob:study-plan-test");
    } finally {
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: originalCreate,
      });
      Object.defineProperty(URL, "revokeObjectURL", {
        configurable: true,
        value: originalRevoke,
      });
    }
  });

  it("returns false safely when URL.createObjectURL is unavailable or throws", () => {
    const originalCreate = URL.createObjectURL;
    Object.defineProperty(URL, "createObjectURL", {
      configurable: true,
      value: undefined,
    });
    try {
      expect(
        downloadTrackStudyPlanMarkdown({ id: "track-regen" }, "# Plan\n"),
      ).toBe(false);

      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: () => {
          throw new Error("Quota exceeded");
        },
      });
      expect(
        downloadTrackStudyPlanMarkdown({ id: "track-regen" }, "# Plan\n"),
      ).toBe(false);
    } finally {
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: originalCreate,
      });
    }
  });
});
