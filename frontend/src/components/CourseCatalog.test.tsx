import { render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";
import type { CourseSummary, CurriculumMap, Source } from "../types";
import { CourseCatalog } from "./CourseCatalog";

const courses: CourseSummary[] = [
  {
    id: "cell-biology",
    title: "Foundations of Cell and Molecular Biology",
    description: "Reason about cells and molecular experiments.",
    domain: "Life sciences",
    level: "Year 1",
    maturity: "partial",
    version: "0.1",
    lesson_count: 4,
    limitations: ["Full course development remains."],
  },
  {
    id: "circuits",
    title: "Circuits I",
    description: "Analyze circuit models.",
    domain: "Engineering",
    level: "Year 2",
    maturity: "catalog-only",
    version: "0.1",
    lesson_count: 0,
    limitations: ["No lessons yet."],
  },
];

describe("catalog maturity and filtering", () => {
  it("reports partial and catalog-only maturity with honest course-depth limits", async () => {
    render(<CourseCatalog courses={courses} enrollments={[]} bookmarks={[]} />);
    expect(screen.getByText("partial")).toBeInTheDocument();
    expect(screen.getByText("catalog-only")).toBeInTheDocument();
    expect(
      screen.getByText(/prototype material with uneven depth/),
    ).toBeInTheDocument();
    await userEvent.selectOptions(
      screen.getByLabelText("Domain"),
      "Engineering",
    );
    expect(
      screen.getByRole("link", { name: "Circuits I" }),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).not.toBeInTheDocument();
  });

  it("shows prerequisite-linked study steps and keeps planned topics distinct", async () => {
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description:
        "Project-authored planning map with no university-equivalency claim.",
      nodes: [
        {
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          domain: "Life sciences",
          level: "Year 1",
          maturity: "partial",
          description: "Study cells and experimental logic.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "High-school biology.",
          },
          package_id: "cell-biology",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "molecular-biology",
          title: "Molecular Biology",
          domain: "Life sciences",
          level: "Year 2",
          maturity: "catalog-only",
          description: "Planned independent molecular biology study area.",
          prerequisites: {
            course_ids: ["cell-biology"],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "Prior cell-biology study is recommended.",
          },
          package_id: null,
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [
        {
          id: "jhu-regenerative-stem-cell-prerequisites",
          title:
            "Johns Hopkins regenerative/stem-cell prerequisite knowledge map",
          description: "A planning map to public program topics.",
          course_ids: ["cell-biology", "molecular-biology"],
          source_ids: [],
          sequence_note:
            "Project planning sequence only; university requirements may differ.",
        },
      ],
      alignment_maps: [],
    };
    render(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={curriculum}
      />,
    );
    expect(
      screen.getByRole("heading", { name: "Curriculum pathways" }),
    ).toBeInTheDocument();
    await userEvent.click(
      screen.getByText(
        "Johns Hopkins regenerative/stem-cell prerequisite knowledge map",
      ),
    );
    expect(
      screen.getByText("Molecular Biology", { selector: "h3" }),
    ).toBeInTheDocument();
    expect(screen.getAllByText("catalog-only")).toHaveLength(2);
    expect(
      screen.getByText(
        /Prerequisites: Foundations of Cell and Molecular Biology/,
      ),
    ).toBeInTheDocument();
    expect(
      screen.getByText(
        /Original lessons and assessments have not been authored/,
      ),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("link", {
        name: /Open available partial package: Foundations of Cell and Molecular Biology/,
      }),
    ).toHaveAttribute("href", "#/course/cell-biology");
  });

  it("renders Goal-Driven Degree Tracks with disclaimers, projects, track filtering, and compact suppression", async () => {
    const trackCourses: CourseSummary[] = [
      ...courses,
      {
        id: "biomaterials",
        title: "Biomaterials & Polymer Scaffolds",
        description:
          "Design scaffolds and evaluate tissue-material compatibility.",
        domain: "Bioengineering",
        level: "Year 3",
        maturity: "partial",
        version: "0.6.0",
        lesson_count: 26,
        limitations: ["Prototype simulation scope."],
      },
    ];
    const trackCurriculum: CurriculumMap = {
      schema_version: "1.0",
      description:
        "Project-authored planning map with no university-equivalency claim.",
      nodes: [
        {
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          domain: "Life sciences",
          level: "Year 1",
          maturity: "partial",
          description: "Reason about cells and molecular experiments.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "Introductory preparation.",
          },
          package_id: "cell-biology",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "biomaterials",
          title: "Biomaterials & Polymer Scaffolds",
          domain: "Bioengineering",
          level: "Year 3",
          maturity: "partial",
          description: "Scaffold selection and fabrication trade-offs.",
          prerequisites: {
            course_ids: ["cell-biology"],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: ["Polymer chemistry"],
            statement: "Complete cell biology first.",
          },
          package_id: "biomaterials",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "tissue-engineering-bioprinting",
          title: "Tissue Engineering & Bioprinting",
          domain: "Bioengineering",
          level: "Year 4",
          maturity: "catalog-only",
          description: "Queued capstone topic for extrusion bioprinting.",
          prerequisites: {
            course_ids: ["biomaterials"],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "Requires biomaterials.",
          },
          package_id: null,
          related_package_ids: ["biomaterials"],
          relation_note: "Start with biomaterials while queued.",
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-regen",
          title: "Regenerative Medicine & Bioengineering",
          goal: "Organize cell biology, biomaterials, and open-source biofabrication projects.",
          non_credential_disclaimer:
            "Self-study planning track only; not an academic degree or credential.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: ["biomaterials"],
          advanced_or_queued_course_ids: ["tissue-engineering-bioprinting"],
          hands_on_projects: [
            {
              id: "open-bioprinter-extruder",
              title: "Open-Source Syringe Extruder Bench Rig",
              summary:
                "Repurpose commodity stepper parts for hydrogel printability checks.",
              cost_and_sourcing_focus:
                "Open-hardware BOM under $150 using commodity syringe pumps.",
              course_ids: ["biomaterials", "tissue-engineering-bioprinting"],
              source_ids: ["open-biofabrication-ref"],
            },
          ],
        },
      ],
    };
    const trackSources: Source[] = [
      {
        id: "open-biofabrication-ref",
        institution: "OpenWetWare",
        title: "Open Syringe Pump Reference",
        url: "https://example.org/open-syringe-pump",
      },
    ];

    const { container, rerender } = render(
      <CourseCatalog
        courses={trackCourses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={trackCurriculum}
        sources={trackSources}
      />,
    );

    const tracksSection = screen
      .getByRole("heading", { name: "Goal-Driven Degree Tracks" })
      .closest("section")!;
    expect(
      within(tracksSection).getByText(
        /not HR degree certificates, academic credit, or accredited credentials/,
      ),
    ).toBeInTheDocument();
    expect(
      within(tracksSection).getByText("3 topics · 2 authored · 1 queued"),
    ).toBeInTheDocument();

    // Expand track details and inspect stages, prerequisites, queued notes, and project links.
    await userEvent.click(
      within(tracksSection).getByText("Regenerative Medicine & Bioengineering"),
    );
    expect(
      within(tracksSection).getByText(
        "Self-study planning track only; not an academic degree or credential.",
      ),
    ).toBeInTheDocument();
    expect(
      within(tracksSection).getByRole("heading", { name: "Foundation" }),
    ).toBeInTheDocument();
    expect(
      within(tracksSection).getByRole("heading", { name: "Core" }),
    ).toBeInTheDocument();
    expect(
      within(tracksSection).getByRole("heading", {
        name: "Advanced & Queued",
      }),
    ).toBeInTheDocument();
    expect(
      within(tracksSection).getByText(
        /Prerequisites: Foundations of Cell and Molecular Biology · Knowledge: Polymer chemistry/,
      ),
    ).toBeInTheDocument();
    expect(
      within(tracksSection).getByText(
        "Queued for full course package authoring (catalog-only planning node).",
      ),
    ).toBeInTheDocument();
    expect(
      within(tracksSection).getByText("Open-Source Syringe Extruder Bench Rig"),
    ).toBeInTheDocument();
    expect(
      within(tracksSection).getByText(
        /Open-hardware BOM under \$150 using commodity syringe pumps\./,
      ),
    ).toBeInTheDocument();
    expect(
      within(tracksSection).getByText(
        "Tissue Engineering & Bioprinting (queued)",
      ),
    ).toBeInTheDocument();
    expect(
      within(tracksSection).getByRole("link", {
        name: /OpenWetWare: Open Syringe Pump Reference/,
      }),
    ).toHaveAttribute("href", "https://example.org/open-syringe-pump");

    // Filter using the button inside the track card.
    const filterButton = within(tracksSection).getByRole("button", {
      name: "Filter catalog to this track",
    });
    await userEvent.click(filterButton);
    expect(filterButton).toHaveAttribute("aria-pressed", "true");

    const status = screen.getByRole("status");
    expect(status).toHaveTextContent(
      /Showing 2 of 2 authored course package\(s\) in Regenerative Medicine & Bioengineering\./,
    );
    expect(status).toHaveTextContent(
      /1 queued catalog-only topic\(s\) in this track/,
    );
    const grid = container.querySelector(".course-grid") as HTMLElement;
    expect(
      within(grid).getByRole("link", {
        name: "Biomaterials & Polymer Scaffolds",
      }),
    ).toBeInTheDocument();
    expect(
      within(grid).queryByRole("link", { name: "Circuits I" }),
    ).not.toBeInTheDocument();

    // Reset via Show all tracks and verify Track select + compact suppression.
    await userEvent.click(
      within(status).getByRole("button", { name: "Show all tracks" }),
    );
    expect(screen.queryByRole("status")).not.toBeInTheDocument();
    expect(filterButton).toHaveAttribute("aria-pressed", "false");
    expect(
      within(grid).getByRole("link", { name: "Circuits I" }),
    ).toBeInTheDocument();

    await userEvent.selectOptions(
      screen.getByLabelText("Track"),
      "track-regen",
    );
    expect(screen.getByRole("status")).toHaveTextContent(
      /Regenerative Medicine & Bioengineering/,
    );

    rerender(
      <CourseCatalog
        courses={trackCourses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={trackCurriculum}
        sources={trackSources}
        compact
      />,
    );
    expect(
      screen.queryByRole("heading", { name: "Goal-Driven Degree Tracks" }),
    ).not.toBeInTheDocument();
  });

  it("filters by Level inside a search landmark and shows linked study tool tags", async () => {
    const { container } = render(
      <CourseCatalog courses={courses} enrollments={[]} bookmarks={[]} />,
    );
    const searchLandmark = container.querySelector(
      'search[aria-label="Filter courses"]',
    ) as HTMLElement | null;
    expect(searchLandmark).not.toBeNull();
    expect(screen.getAllByText("4 study tools")).toHaveLength(2);
    await userEvent.selectOptions(
      within(searchLandmark!).getByLabelText("Level"),
      "Year 2",
    );
    expect(
      screen.getByRole("link", { name: "Circuits I" }),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).not.toBeInTheDocument();
  });

  it("renders native track progress bars and interactive prerequisite dependency map reflecting enrollments", async () => {
    const user = userEvent.setup();
    const trackCourses: CourseSummary[] = [
      ...courses,
      {
        id: "biomaterials",
        title: "Biomaterials & Polymer Scaffolds",
        description:
          "Design scaffolds and evaluate tissue-material compatibility.",
        domain: "Bioengineering",
        level: "Year 3",
        maturity: "partial",
        version: "0.6.0",
        lesson_count: 26,
        limitations: ["Prototype simulation scope."],
      },
    ];
    const trackCurriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Project-authored planning map.",
      nodes: [
        {
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          domain: "Life sciences",
          level: "Year 1",
          maturity: "partial",
          description: "Reason about cells.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "None.",
          },
          package_id: "cell-biology",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "biomaterials",
          title: "Biomaterials & Polymer Scaffolds",
          domain: "Bioengineering",
          level: "Year 3",
          maturity: "partial",
          description: "Scaffold design.",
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
        {
          id: "tissue-engineering-bioprinting",
          title: "Tissue Engineering & Bioprinting",
          domain: "Bioengineering",
          level: "Year 4",
          maturity: "catalog-only",
          description: "Queued capstone.",
          prerequisites: {
            course_ids: ["biomaterials"],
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
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-regen",
          title: "Regenerative Medicine & Bioengineering",
          goal: "Organize cell biology and biofabrication.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: ["biomaterials"],
          advanced_or_queued_course_ids: ["tissue-engineering-bioprinting"],
          hands_on_projects: [],
        },
      ],
    };

    const { container, rerender } = render(
      <CourseCatalog
        courses={trackCourses}
        enrollments={[
          {
            course_id: "cell-biology",
            content_version: "0.1",
            created_at: "2026-01-01T00:00:00Z",
          },
        ]}
        bookmarks={[]}
        curriculum={trackCurriculum}
      />,
    );

    const trackCard = container.querySelector(
      "details.track-card",
    ) as HTMLDetailsElement;
    expect(trackCard.querySelectorAll("summary")).toHaveLength(1);

    await user.click(
      within(trackCard).getByText("Regenerative Medicine & Bioengineering"),
    );

    const progressBar = within(trackCard).getByRole("progressbar", {
      name: "Track progress: 1 of 3 courses enrolled (2 authored)",
    });
    expect(progressBar.tagName).toBe("PROGRESS");
    expect(progressBar).toHaveAttribute("value", "1");
    expect(progressBar).toHaveAttribute("max", "3");
    expect(progressBar).not.toHaveAttribute("tabindex");
    expect(progressBar.textContent).toBe("");

    const prereqSummary = await within(trackCard).findByText(
      "Prerequisite dependency map (3 stages)",
    );
    await user.click(prereqSummary);

    const prereqMap = trackCard.querySelector(
      "details.track-prereq-map",
    ) as HTMLDetailsElement;
    expect(prereqMap.open).toBe(true);
    expect(
      within(prereqMap).getByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).toHaveAttribute("href", "#/course/cell-biology");
    expect(within(prereqMap).getByText("Enrolled")).toBeInTheDocument();
    expect(within(prereqMap).getByText("Available")).toBeInTheDocument();
    expect(within(prereqMap).getByText("Queued")).toBeInTheDocument();

    const satisfiedChip = within(prereqMap).getByText(
      /Requires: Foundations of Cell and Molecular Biology \(enrolled\)/,
    );
    expect(satisfiedChip).toHaveAttribute("data-satisfied", "true");

    const pendingChip = within(prereqMap).getByText(
      /Requires: Biomaterials & Polymer Scaffolds \(pending\)/,
    );
    expect(pendingChip).toHaveAttribute("data-satisfied", "false");

    rerender(
      <CourseCatalog
        courses={trackCourses}
        enrollments={[
          {
            course_id: "cell-biology",
            content_version: "0.1",
            created_at: "2026-01-01T00:00:00Z",
          },
          {
            course_id: "biomaterials",
            content_version: "0.6.0",
            created_at: "2026-01-02T00:00:00Z",
          },
        ]}
        bookmarks={[]}
        curriculum={trackCurriculum}
      />,
    );

    await waitFor(() => {
      const updatedBar = within(trackCard).getByRole("progressbar", {
        name: "Track progress: 2 of 3 courses enrolled (2 authored)",
      });
      expect(updatedBar).toHaveAttribute("value", "2");
    });
    expect(
      within(prereqMap).getByText(
        /Requires: Biomaterials & Polymer Scaffolds \(enrolled\)/,
      ),
    ).toHaveAttribute("data-satisfied", "true");
  });

  it("matches Study Tool and Bench Practice keywords in search and filters by Has bench practice", async () => {
    const user = userEvent.setup();
    const mixedCourses: CourseSummary[] = [
      ...courses,
      {
        id: "synthetic-no-bench-seminar",
        title: "Synthetic Seminar Without Bench Lab",
        description: "Fixture course intentionally lacking a bench protocol.",
        domain: "Mathematics",
        level: "Year 1",
        maturity: "partial",
        version: "0.1.0",
        lesson_count: 14,
        limitations: ["Prototype simulation scope."],
      },
    ];
    const { container } = render(
      <CourseCatalog courses={mixedCourses} enrollments={[]} bookmarks={[]} />,
    );
    const grid = container.querySelector(".course-grid") as HTMLElement;
    const searchInput = screen.getByLabelText("Search courses");

    // Search by linked Study Tool title ("RC charging and discharging" -> circuits)
    await user.type(searchInput, "RC charging");
    expect(
      within(grid).getByRole("link", { name: "Circuits I" }),
    ).toBeInTheDocument();
    expect(
      within(grid).queryByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).not.toBeInTheDocument();

    // Search by linked Bench Practice protocol title ("Hemocytometer..." -> cell-biology)
    await user.clear(searchInput);
    await user.type(searchInput, "Hemocytometer");
    expect(
      within(grid).getByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).toBeInTheDocument();
    expect(
      within(grid).queryByRole("link", { name: "Circuits I" }),
    ).not.toBeInTheDocument();

    // Clear search and toggle "Has bench practice"
    await user.clear(searchInput);
    expect(
      within(grid).getByRole("link", {
        name: "Synthetic Seminar Without Bench Lab",
      }),
    ).toBeInTheDocument();

    const benchToggle = screen.getByRole("checkbox", {
      name: "Has bench practice",
    });
    await user.click(benchToggle);
    expect(benchToggle).toBeChecked();
    expect(
      within(grid).getByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).toBeInTheDocument();
    expect(
      within(grid).getByRole("link", { name: "Circuits I" }),
    ).toBeInTheDocument();
    expect(
      within(grid).queryByRole("link", {
        name: "Synthetic Seminar Without Bench Lab",
      }),
    ).not.toBeInTheDocument();

    await user.click(benchToggle);
    expect(
      within(grid).getByRole("link", {
        name: "Synthetic Seminar Without Bench Lab",
      }),
    ).toBeInTheDocument();
  });

  it("supports Enrolled only, Bookmarked only toggles and Sort by ordering", async () => {
    const user = userEvent.setup();
    const sortableCourses: CourseSummary[] = [
      {
        id: "cell-biology",
        title: "Foundations of Cell and Molecular Biology",
        description: "Cell experiments.",
        domain: "Life sciences",
        level: "Year 1",
        maturity: "partial",
        version: "0.1",
        lesson_count: 4,
        limitations: [],
      },
      {
        id: "circuits",
        title: "Circuits I",
        description: "Circuit models.",
        domain: "Engineering",
        level: "Year 2",
        maturity: "partial",
        version: "0.1",
        lesson_count: 18,
        limitations: [],
      },
      {
        id: "analytical-chemistry",
        title: "Analytical Chemistry",
        description: "Quantitative measurements.",
        domain: "Chemistry",
        level: "Year 2",
        maturity: "partial",
        version: "0.1",
        lesson_count: 10,
        limitations: [],
      },
    ];

    const { container, rerender } = render(
      <CourseCatalog
        courses={sortableCourses}
        enrollments={[]}
        bookmarks={[]}
      />,
    );
    expect(
      screen.queryByRole("button", { name: "Enrolled only" }),
    ).not.toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: "Bookmarked only" }),
    ).not.toBeInTheDocument();

    const grid = container.querySelector(".course-grid") as HTMLElement;
    const cardTitles = () =>
      Array.from(grid.querySelectorAll("article h3 a")).map(
        (el) => el.textContent,
      );

    expect(cardTitles()).toEqual([
      "Foundations of Cell and Molecular Biology",
      "Circuits I",
      "Analytical Chemistry",
    ]);

    const sortSelect = screen.getByLabelText("Sort by");
    await user.selectOptions(sortSelect, "title");
    expect(cardTitles()).toEqual([
      "Analytical Chemistry",
      "Circuits I",
      "Foundations of Cell and Molecular Biology",
    ]);

    await user.selectOptions(sortSelect, "lessons");
    expect(cardTitles()).toEqual([
      "Circuits I",
      "Analytical Chemistry",
      "Foundations of Cell and Molecular Biology",
    ]);

    await user.selectOptions(sortSelect, "curriculum");
    expect(cardTitles()).toEqual([
      "Foundations of Cell and Molecular Biology",
      "Circuits I",
      "Analytical Chemistry",
    ]);

    rerender(
      <CourseCatalog
        courses={sortableCourses}
        enrollments={[
          {
            course_id: "cell-biology",
            content_version: "0.1",
            created_at: "2026-01-01T00:00:00Z",
          },
        ]}
        bookmarks={["analytical-chemistry"]}
      />,
    );

    const enrolledBtn = screen.getByRole("button", { name: "Enrolled only" });
    const bookmarkedBtn = screen.getByRole("button", {
      name: "Bookmarked only",
    });
    expect(enrolledBtn).toHaveAttribute("aria-pressed", "false");
    expect(bookmarkedBtn).toHaveAttribute("aria-pressed", "false");

    await user.click(enrolledBtn);
    expect(enrolledBtn).toHaveAttribute("aria-pressed", "true");
    expect(cardTitles()).toEqual(["Foundations of Cell and Molecular Biology"]);

    await user.click(enrolledBtn);
    await user.click(bookmarkedBtn);
    expect(bookmarkedBtn).toHaveAttribute("aria-pressed", "true");
    expect(cardTitles()).toEqual(["Analytical Chemistry"]);
  });
});
