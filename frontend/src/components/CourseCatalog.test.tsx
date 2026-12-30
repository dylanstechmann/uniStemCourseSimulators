import {
  act,
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";
import { benchCatalog } from "../benchCatalog";
import { studyToolCatalog } from "../studyToolCatalog";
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
        name: "Advanced",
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
      name: "Filter catalog to this track for Regenerative Medicine & Bioengineering",
    });
    await userEvent.click(filterButton);
    expect(filterButton).toHaveAttribute("aria-pressed", "true");

    const status = container.querySelector(
      ".track-filter-status",
    ) as HTMLElement;
    expect(status).not.toBeNull();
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
    expect(container.querySelector(".track-filter-status")).toBeNull();
    expect(filterButton).toHaveAttribute("aria-pressed", "false");
    expect(
      within(grid).getByRole("link", { name: "Circuits I" }),
    ).toBeInTheDocument();

    await userEvent.selectOptions(
      screen.getByLabelText("Track"),
      "track-regen",
    );
    expect(container.querySelector(".track-filter-status")).toHaveTextContent(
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
    expect(screen.getByText("6 study tools")).toBeInTheDocument();
    expect(screen.getByText("4 study tools")).toBeInTheDocument();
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

  it("filters degree tracks by type, syncs Expand all/Collapse all aria-expanded, and displays dynamic linked tool & bench counts", async () => {
    const user = userEvent.setup();
    const multiTrackCourses: CourseSummary[] = [
      ...courses,
      {
        id: "nuclear-engineering",
        title: "Nuclear Engineering Foundations",
        description: "Neutron transport, shielding, and reactor kinetics.",
        domain: "Engineering",
        level: "Year 4",
        maturity: "partial",
        version: "0.2.0",
        lesson_count: 12,
        limitations: ["Prototype simulation scope."],
      },
    ];
    const multiTrackCurriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Planning map with mission and discipline tracks.",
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
          id: "circuits",
          title: "Circuits I",
          domain: "Engineering",
          level: "Year 2",
          maturity: "partial",
          description: "Analyze circuit models.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "None.",
          },
          package_id: "circuits",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "nuclear-engineering",
          title: "Nuclear Engineering Foundations",
          domain: "Engineering",
          level: "Year 4",
          maturity: "partial",
          description: "Reactor kinetics and radiation shielding.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "None.",
          },
          package_id: "nuclear-engineering",
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-foundational-stem-engineering-core",
          title: "Foundational STEM & Quantitative Engineering Core",
          goal: "Build quantitative foundations across science and engineering.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: ["circuits"],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-regenerative-medicine-bioengineering",
          title: "Regenerative Medicine, Anti-Aging & Bioengineering",
          goal: "Connect cell biology to biofabrication workflows.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-electrical-computer-engineering",
          title: "Electrical & Computer Engineering",
          goal: "Model circuits, signals, and embedded electronics.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: [],
          core_course_ids: ["circuits"],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-nuclear-engineering-radiation-systems",
          title: "Nuclear Engineering & Radiation Systems",
          goal: "Analyze neutron transport, shielding, and decay heat.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: [],
          core_course_ids: ["nuclear-engineering"],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    const { container } = render(
      <CourseCatalog
        courses={multiTrackCourses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={multiTrackCurriculum}
      />,
    );

    const tracksSection = screen
      .getByRole("heading", { name: "Goal-Driven Degree Tracks" })
      .closest("section")!;
    const groupBar = within(tracksSection).getByRole("group", {
      name: "Filter degree tracks by type",
    });

    const allBtn = within(groupBar).getByRole("button", {
      name: "All tracks (4)",
    });
    const missionsBtn = within(groupBar).getByRole("button", {
      name: "Interdisciplinary missions (2)",
    });
    const disciplinesBtn = within(groupBar).getByRole("button", {
      name: "Discipline degrees (2)",
    });
    expect(allBtn).toHaveAttribute("aria-pressed", "true");
    expect(missionsBtn).toHaveAttribute("aria-pressed", "false");
    expect(disciplinesBtn).toHaveAttribute("aria-pressed", "false");

    // Non-exclusive details cards have no `name` attribute and start collapsed.
    const getVisibleTrackCards = () =>
      Array.from(
        tracksSection.querySelectorAll("details.track-card"),
      ) as HTMLDetailsElement[];
    expect(getVisibleTrackCards()).toHaveLength(4);
    for (const card of getVisibleTrackCards()) {
      expect(card).not.toHaveAttribute("name");
      expect(card.open).toBe(false);
    }

    // Expand all / Collapse all aria-expanded synchronization
    const expandAllBtn = within(tracksSection).getByRole("button", {
      name: "Expand all",
    });
    expect(expandAllBtn).toHaveAttribute("aria-expanded", "false");

    await user.click(expandAllBtn);
    expect(
      within(tracksSection).getByRole("button", { name: "Collapse all" }),
    ).toHaveAttribute("aria-expanded", "true");
    expect(getVisibleTrackCards().every((card) => card.open)).toBe(true);

    // Manually closing one track returns to mixed state ("Expand all", aria-expanded="false")
    await user.click(
      within(tracksSection).getByText("Electrical & Computer Engineering"),
    );
    await waitFor(() => {
      const toggle = within(tracksSection).getByRole("button", {
        name: "Expand all",
      });
      expect(toggle).toHaveAttribute("aria-expanded", "false");
    });

    // Clicking Expand all again opens every visible track, and Collapse all closes all
    await user.click(
      within(tracksSection).getByRole("button", { name: "Expand all" }),
    );
    expect(getVisibleTrackCards().every((card) => card.open)).toBe(true);
    await user.click(
      within(tracksSection).getByRole("button", { name: "Collapse all" }),
    );
    expect(getVisibleTrackCards().every((card) => !card.open)).toBe(true);
    expect(
      within(tracksSection).getByRole("button", { name: "Expand all" }),
    ).toHaveAttribute("aria-expanded", "false");

    // Filter to Discipline degrees only
    await user.click(disciplinesBtn);
    expect(disciplinesBtn).toHaveAttribute("aria-pressed", "true");
    expect(allBtn).toHaveAttribute("aria-pressed", "false");
    expect(getVisibleTrackCards()).toHaveLength(2);
    expect(
      within(tracksSection).getByText("Electrical & Computer Engineering"),
    ).toBeInTheDocument();
    expect(
      within(tracksSection).getByText(
        "Nuclear Engineering & Radiation Systems",
      ),
    ).toBeInTheDocument();
    expect(
      within(tracksSection).queryByText(
        "Foundational STEM & Quantitative Engineering Core",
      ),
    ).not.toBeInTheDocument();

    // Verify dynamic linked Study tools & Bench practice counts and links
    const expectedNuclearTools = studyToolCatalog.filter((tool) =>
      tool.courseIds.includes("nuclear-engineering"),
    ).length;
    const expectedNuclearBench = benchCatalog.filter((protocol) =>
      protocol.courseIds.includes("nuclear-engineering"),
    ).length;
    expect(expectedNuclearTools).toBeGreaterThan(0);

    const nuclearCard = tracksSection.querySelector(
      "details.track-card:last-of-type",
    ) as HTMLDetailsElement;
    await user.click(
      within(nuclearCard).getByText("Nuclear Engineering & Radiation Systems"),
    );
    expect(nuclearCard.open).toBe(true);
    expect(
      within(nuclearCard).getByText(
        `${expectedNuclearTools} linked study ${expectedNuclearTools === 1 ? "tool" : "tools"}`,
      ),
    ).toBeInTheDocument();
    expect(
      within(nuclearCard).getByText(
        `${expectedNuclearBench} linked bench ${expectedNuclearBench === 1 ? "lab" : "labs"}`,
      ),
    ).toBeInTheDocument();
    expect(
      within(nuclearCard).getByRole("link", {
        name: "Open track study tools for Nuclear Engineering & Radiation Systems",
      }),
    ).toHaveAttribute(
      "href",
      "#/tools?track=track-nuclear-engineering-radiation-systems",
    );
    expect(
      within(nuclearCard).getByRole("link", {
        name: "Open track bench labs for Nuclear Engineering & Radiation Systems",
      }),
    ).toHaveAttribute(
      "href",
      "#/bench?track=track-nuclear-engineering-radiation-systems",
    );

    // Filter to Interdisciplinary missions only
    await user.click(missionsBtn);
    expect(missionsBtn).toHaveAttribute("aria-pressed", "true");
    expect(getVisibleTrackCards()).toHaveLength(2);
    expect(
      within(tracksSection).getByText(
        "Foundational STEM & Quantitative Engineering Core",
      ),
    ).toBeInTheDocument();
    expect(
      container.querySelectorAll("section.track-section details.track-card"),
    ).toHaveLength(2);
  });

  it("deep-links to a degree track via initialTrackId, opening its card, ensuring visibility, and filtering the catalog", async () => {
    const user = userEvent.setup();
    const deepLinkCurriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Deep-link test map.",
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
          id: "circuits",
          title: "Circuits I",
          domain: "Engineering",
          level: "Year 2",
          maturity: "partial",
          description: "Analyze circuit models.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "None.",
          },
          package_id: "circuits",
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-regenerative-medicine-bioengineering",
          title: "Regenerative Medicine, Anti-Aging & Bioengineering",
          goal: "Cell and tissue engineering.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-electrical-computer-engineering",
          title: "Electrical & Computer Engineering",
          goal: "Circuit analysis and embedded systems.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: [],
          core_course_ids: ["circuits"],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    const { container, rerender } = render(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={deepLinkCurriculum}
        initialTrackId="track-electrical-computer-engineering"
      />,
    );

    const tracksSection = screen
      .getByRole("heading", { name: "Goal-Driven Degree Tracks" })
      .closest("section")!;
    const trackCards = Array.from(
      tracksSection.querySelectorAll("details.track-card"),
    ) as HTMLDetailsElement[];
    expect(trackCards[0].open).toBe(false);
    expect(trackCards[1].open).toBe(true);

    const status = container.querySelector(
      ".track-filter-status",
    ) as HTMLElement;
    expect(status).not.toBeNull();
    expect(status).toHaveTextContent(/Electrical & Computer Engineering/);
    const grid = container.querySelector(".course-grid") as HTMLElement;
    expect(
      within(grid).getByRole("link", { name: "Circuits I" }),
    ).toBeInTheDocument();
    expect(
      within(grid).queryByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).not.toBeInTheDocument();

    // Switch group filter to Discipline degrees, then deep-link to a mission track
    await user.click(
      within(tracksSection).getByRole("button", {
        name: "Discipline degrees (1)",
      }),
    );
    expect(
      within(tracksSection).queryByText(
        "Regenerative Medicine, Anti-Aging & Bioengineering",
      ),
    ).not.toBeInTheDocument();

    rerender(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={deepLinkCurriculum}
        initialTrackId="track-regenerative-medicine-bioengineering"
      />,
    );

    expect(
      within(tracksSection).getByRole("button", { name: "All tracks (2)" }),
    ).toHaveAttribute("aria-pressed", "true");
    const updatedCards = Array.from(
      tracksSection.querySelectorAll("details.track-card"),
    ) as HTMLDetailsElement[];
    expect(updatedCards[0].open).toBe(true);
    expect(container.querySelector(".track-filter-status")).toHaveTextContent(
      /Regenerative Medicine, Anti-Aging & Bioengineering/,
    );
    expect(
      within(grid).getByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).toBeInTheDocument();

    // Clicking "Show all tracks" in .track-filter-status clears the track filter and moves focus to the catalog heading
    await user.click(screen.getByRole("button", { name: "Show all tracks" }));
    expect(container.querySelector(".track-filter-status")).toBeNull();
    expect(
      screen.getByRole("heading", { name: "Course catalog", level: 2 }),
    ).toHaveFocus();
  });

  afterEach(() => {
    vi.useRealTimers();
    vi.restoreAllMocks();
  });

  it("provides disambiguated track links and an accessible Copy track link button with live feedback and error handling", async () => {
    const writeText = vi.fn().mockResolvedValue(undefined);
    const originalClipboard = navigator.clipboard;
    Object.defineProperty(navigator, "clipboard", {
      configurable: true,
      value: { writeText },
    });

    const multiTrackCurriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Disambiguated controls map.",
      nodes: [
        {
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          domain: "Life sciences",
          level: "Year 1",
          maturity: "partial",
          description: "Cells.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "cell-biology",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "circuits",
          title: "Circuits I",
          domain: "Engineering",
          level: "Year 2",
          maturity: "partial",
          description: "Circuits.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "circuits",
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-regenerative-medicine-bioengineering",
          title: "Regenerative Medicine & Bioengineering",
          goal: "Cell biology and biofabrication.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-electrical-computer-engineering",
          title: "Electrical & Computer Engineering",
          goal: "Circuits and embedded electronics.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: [],
          core_course_ids: ["circuits"],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    try {
      render(
        <CourseCatalog
          courses={courses}
          enrollments={[]}
          bookmarks={[]}
          curriculum={multiTrackCurriculum}
        />,
      );

      // Expand both tracks so all links and copy buttons are exposed simultaneously
      fireEvent.click(screen.getByRole("button", { name: "Expand all" }));

      expect(
        screen.getByRole("link", {
          name: "Open track study tools for Regenerative Medicine & Bioengineering",
        }),
      ).toHaveAttribute(
        "href",
        "#/tools?track=track-regenerative-medicine-bioengineering",
      );
      expect(
        screen.getByRole("link", {
          name: "Open track bench labs for Electrical & Computer Engineering",
        }),
      ).toHaveAttribute(
        "href",
        "#/bench?track=track-electrical-computer-engineering",
      );

      const copyBtn = screen.getByRole("button", {
        name: "Copy track link for Electrical & Computer Engineering",
      });
      const trackActions = copyBtn.closest(".track-actions") as HTMLElement;
      expect(copyBtn).toHaveAttribute("type", "button");
      expect(copyBtn).toBeEnabled();

      const status = trackActions.querySelector(
        ".track-actions-status",
      ) as HTMLElement;
      expect(status).not.toBeNull();
      expect(status).toHaveAttribute("aria-live", "polite");
      expect(status).toHaveAttribute("aria-atomic", "true");
      expect(status.textContent).toBe("");
      expect(status.querySelector('[aria-live], [role="status"]')).toBeNull();

      vi.useFakeTimers();
      await act(async () => {
        fireEvent.click(copyBtn);
      });
      expect(writeText).toHaveBeenCalledWith(
        `${window.location.origin}${window.location.pathname}#/courses?track=track-electrical-computer-engineering`,
      );
      expect(copyBtn).toBeEnabled();
      expect(copyBtn).toHaveAttribute("data-copied", "");
      expect(copyBtn.contains(status)).toBe(false);
      expect(status.textContent).toBe("Copied track link");

      // Repeat click appends \u00A0 for VoiceOver repeat announcement
      await act(async () => {
        fireEvent.click(copyBtn);
      });
      expect(status.textContent).toBe("Copied track link\u00A0");

      // Clears after 2000ms
      act(() => {
        vi.advanceTimersByTime(2000);
      });
      expect(status.textContent).toBe("");

      // Failure path persists past 2000ms until user retries
      writeText.mockRejectedValueOnce(new Error("Clipboard denied"));
      await act(async () => {
        fireEvent.click(copyBtn);
      });
      expect(copyBtn).toBeEnabled();
      expect(copyBtn).toHaveAttribute("data-failed", "");
      expect(status.textContent).toBe("Copy failed");

      act(() => {
        vi.advanceTimersByTime(5000);
      });
      expect(status.textContent).toBe("Copy failed");

      // Retry clears failure and announces success
      await act(async () => {
        fireEvent.click(copyBtn);
      });
      expect(copyBtn).toHaveAttribute("data-copied", "");
      expect(status.textContent).toBe("Copied track link");
    } finally {
      Object.defineProperty(navigator, "clipboard", {
        configurable: true,
        value: originalClipboard,
      });
    }
  });

  it("downloads a degree track Markdown study plan with disambiguated label, Blob invocation, deferred revocation, and live status announcement", async () => {
    const createObjectURL = vi.fn(() => "blob:track-plan-url");
    const revokeObjectURL = vi.fn();
    const clickSpy = vi
      .spyOn(HTMLAnchorElement.prototype, "click")
      .mockImplementation(() => {});
    const removeSpy = vi.spyOn(HTMLAnchorElement.prototype, "remove");
    let capturedAnchor: HTMLAnchorElement | null = null;
    const originalAppend = document.body.append.bind(document.body);
    vi.spyOn(document.body, "append").mockImplementation((...nodes) => {
      for (const node of nodes) {
        if (node instanceof HTMLAnchorElement) {
          capturedAnchor = node;
        }
      }
      originalAppend(...nodes);
    });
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

    const downloadCurriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Download test map.",
      nodes: [
        {
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          domain: "Life sciences",
          level: "Year 1",
          maturity: "partial",
          description: "Cells.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "cell-biology",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "circuits",
          title: "Circuits I",
          domain: "Engineering",
          level: "Year 2",
          maturity: "partial",
          description: "Circuits.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "circuits",
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-regen",
          title: "Regenerative Medicine & Bioengineering",
          goal: "Cell biology and biofabrication.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "!!!",
          title: "Electrical & Computer Engineering",
          goal: "Circuits and electronics.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: [],
          core_course_ids: ["circuits"],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    try {
      render(
        <CourseCatalog
          courses={courses}
          enrollments={[
            {
              course_id: "cell-biology",
              content_version: "0.1",
              created_at: "2026-01-01T00:00:00Z",
            },
          ]}
          bookmarks={[]}
          curriculum={downloadCurriculum}
        />,
      );

      fireEvent.click(screen.getByRole("button", { name: "Expand all" }));

      const downloadBtn = screen.getByRole("button", {
        name: "Download study plan (.md) for Regenerative Medicine & Bioengineering",
      });
      const fallbackDownloadBtn = screen.getByRole("button", {
        name: "Download study plan (.md) for Electrical & Computer Engineering",
      });
      expect(fallbackDownloadBtn).toBeInTheDocument();

      const trackActions = downloadBtn.closest(".track-actions") as HTMLElement;
      expect(downloadBtn).toHaveAttribute("type", "button");
      expect(downloadBtn).toBeEnabled();

      const status = trackActions.querySelector(
        ".track-actions-status",
      ) as HTMLElement;
      expect(status).not.toBeNull();
      expect(status).toHaveAttribute("aria-live", "polite");
      expect(status).toHaveAttribute("aria-atomic", "true");
      expect(status.textContent).toBe("");
      expect(status.querySelector('[aria-live], [role="status"]')).toBeNull();

      vi.useFakeTimers();
      act(() => {
        fireEvent.click(downloadBtn);
      });

      expect(createObjectURL).toHaveBeenCalledTimes(1);
      const blobArg = (createObjectURL.mock.calls[0] as unknown[])[0] as Blob;
      expect(blobArg).toBeInstanceOf(Blob);
      expect(blobArg.type).toBe("text/markdown;charset=utf-8");
      expect(capturedAnchor).not.toBeNull();
      expect(capturedAnchor!.download).toBe("track-regen-study-plan.md");
      expect(clickSpy).toHaveBeenCalledTimes(1);
      expect(removeSpy).toHaveBeenCalledTimes(1);
      expect(capturedAnchor!.isConnected).toBe(false);

      expect(downloadBtn).toBeEnabled();
      expect(downloadBtn).toHaveAttribute("data-downloaded", "");
      expect(downloadBtn.contains(status)).toBe(false);
      expect(status.textContent).toBe("Downloaded study plan");
      expect(revokeObjectURL).not.toHaveBeenCalled();

      // Repeat click appends \u00A0 for VoiceOver repeat announcement
      act(() => {
        fireEvent.click(downloadBtn);
      });
      expect(status.textContent).toBe("Downloaded study plan\u00A0");

      // Feedback clears after 2000ms while Blob URL revocation stays deferred until 10_000 ms
      act(() => {
        vi.advanceTimersByTime(2000);
      });
      expect(status.textContent).toBe("");
      expect(revokeObjectURL).not.toHaveBeenCalled();

      act(() => {
        vi.advanceTimersByTime(8000);
      });
      expect(revokeObjectURL).toHaveBeenCalledWith("blob:track-plan-url");

      // Verify safeId fallback when track.id sanitizes to empty string
      act(() => {
        fireEvent.click(fallbackDownloadBtn);
      });
      expect(capturedAnchor!.download).toBe("degree-track-study-plan.md");
      const fallbackStatus = fallbackDownloadBtn
        .closest(".track-actions")!
        .querySelector(".track-actions-status") as HTMLElement;
      expect(fallbackStatus.textContent).toBe("Downloaded study plan");

      // Failure path persists past 2000ms until retry
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: undefined,
      });
      act(() => {
        fireEvent.click(downloadBtn);
      });
      expect(downloadBtn).toBeEnabled();
      expect(downloadBtn).toHaveAttribute("data-failed", "");
      expect(status.textContent).toBe("Download failed");

      act(() => {
        vi.advanceTimersByTime(5000);
      });
      expect(status.textContent).toBe("Download failed");

      // Retry restores success
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: createObjectURL,
      });
      act(() => {
        fireEvent.click(downloadBtn);
      });
      expect(downloadBtn).toHaveAttribute("data-downloaded", "");
      expect(status.textContent).toBe("Downloaded study plan");

      // Verify .md contents
      vi.useRealTimers();
      const mdText = await new Promise<string>((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(String(reader.result));
        reader.onerror = () => reject(reader.error);
        reader.readAsText(blobArg);
      });
      expect(mdText).toContain(
        "# Regenerative Medicine & Bioengineering — Self-Study Plan",
      );
      expect(mdText).toContain(
        "- [x] Foundations of Cell and Molecular Biology",
      );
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

  it("filters courses by Prerequisites met for both unauthenticated readers and authenticated learners with enrollments", async () => {
    const user = userEvent.setup();
    const stagedCourses: CourseSummary[] = [
      {
        id: "cell-biology",
        title: "Foundations of Cell and Molecular Biology",
        description: "Introductory cell biology.",
        domain: "Life sciences",
        level: "Year 1",
        maturity: "partial",
        version: "0.1",
        lesson_count: 6,
        limitations: [],
      },
      {
        id: "biomaterials",
        title: "Biomaterials & Polymer Scaffolds",
        description: "Scaffold design requiring cell biology.",
        domain: "Bioengineering",
        level: "Year 3",
        maturity: "partial",
        version: "0.1",
        lesson_count: 10,
        limitations: [],
      },
      {
        id: "bioprinting-capstone",
        title: "Tissue Bioprinting Capstone",
        description: "Requires both cell biology and biomaterials.",
        domain: "Bioengineering",
        level: "Year 4",
        maturity: "partial",
        version: "0.1",
        lesson_count: 8,
        limitations: [],
      },
    ];
    const prereqCurriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Prerequisite filter test map.",
      nodes: [
        {
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          domain: "Life sciences",
          level: "Year 1",
          maturity: "partial",
          description: "Entry-level course.",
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
          description: "Requires cell biology.",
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
          id: "bioprinting-capstone",
          title: "Tissue Bioprinting Capstone",
          domain: "Bioengineering",
          level: "Year 4",
          maturity: "partial",
          description: "Requires cell biology and biomaterials.",
          prerequisites: {
            course_ids: ["cell-biology", "biomaterials"],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "Requires cell biology and biomaterials.",
          },
          package_id: "bioprinting-capstone",
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [],
    };

    // Without curriculum nodes, checkbox is hidden
    const { container, rerender } = render(
      <CourseCatalog courses={stagedCourses} enrollments={[]} bookmarks={[]} />,
    );
    expect(
      screen.queryByRole("checkbox", { name: "Prerequisites met" }),
    ).toBeNull();

    // Unauthenticated reader (0 enrollments): only 0-prerequisite courses shown when checked
    rerender(
      <CourseCatalog
        courses={stagedCourses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={prereqCurriculum}
      />,
    );

    const grid = container.querySelector(".course-grid") as HTMLElement;
    const prereqToggle = screen.getByRole("checkbox", {
      name: "Prerequisites met",
    });
    expect(prereqToggle).not.toBeChecked();
    expect(
      within(grid).getByRole("link", {
        name: "Biomaterials & Polymer Scaffolds",
      }),
    ).toBeInTheDocument();

    await user.click(prereqToggle);
    expect(prereqToggle).toBeChecked();
    expect(
      within(grid).getByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).toBeInTheDocument();
    expect(
      within(grid).queryByRole("link", {
        name: "Biomaterials & Polymer Scaffolds",
      }),
    ).toBeNull();
    expect(
      within(grid).queryByRole("link", {
        name: "Tissue Bioprinting Capstone",
      }),
    ).toBeNull();

    // Authenticated learner enrolled in cell-biology unlocks Biomaterials while keeping Capstone hidden
    rerender(
      <CourseCatalog
        courses={stagedCourses}
        enrollments={[
          {
            course_id: "cell-biology",
            content_version: "0.1",
            created_at: "2026-01-01T00:00:00Z",
          },
        ]}
        bookmarks={[]}
        curriculum={prereqCurriculum}
      />,
    );

    expect(
      within(grid).getByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).toBeInTheDocument();
    expect(
      within(grid).getByRole("link", {
        name: "Biomaterials & Polymer Scaffolds",
      }),
    ).toBeInTheDocument();
    expect(
      within(grid).queryByRole("link", {
        name: "Tissue Bioprinting Capstone",
      }),
    ).toBeNull();
  });

  it("shows Clear filters button in empty state and clarifies Prerequisites met hint via hasSession", async () => {
    const user = userEvent.setup();
    const prereqCurriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Hint test map.",
      nodes: [
        {
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          domain: "Life sciences",
          level: "Year 1",
          maturity: "partial",
          description: "Entry.",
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
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [],
    };

    const { rerender } = render(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        hasSession={false}
        curriculum={prereqCurriculum}
      />,
    );

    const prereqCheckbox = screen.getByRole("checkbox", {
      name: "Prerequisites met",
    });
    expect(prereqCheckbox).toHaveAccessibleDescription(
      "Shows entry courses with no required prerequisites.",
    );

    // Authenticated with enrollments updates the hint
    rerender(
      <CourseCatalog
        courses={courses}
        enrollments={[
          {
            course_id: "cell-biology",
            content_version: "0.1",
            created_at: "2026-01-01T00:00:00Z",
          },
        ]}
        bookmarks={[]}
        hasSession
        curriculum={prereqCurriculum}
      />,
    );
    expect(prereqCheckbox).toHaveAccessibleDescription(
      "Shows courses whose required prerequisites are enrolled.",
    );

    // Empty state renders Clear filters and resets filters on click
    const searchInput = screen.getByLabelText("Search courses");
    await user.type(searchInput, "nonexistent-course-query");
    expect(
      screen.getByText("No courses match these filters."),
    ).toBeInTheDocument();
    const clearBtn = screen.getByRole("button", { name: "Clear filters" });
    await user.click(clearBtn);
    expect(searchInput).toHaveValue("");
    expect(
      screen.getByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).toBeInTheDocument();
  });

  it("scrolls and focuses the matched track summary on initialTrackId while respecting prefers-reduced-motion", () => {
    const scrollIntoView = vi.fn();
    Object.defineProperty(Element.prototype, "scrollIntoView", {
      configurable: true,
      value: scrollIntoView,
    });
    const originalMatchMedia = window.matchMedia;
    Object.defineProperty(window, "matchMedia", {
      configurable: true,
      value: vi.fn().mockImplementation((query: string) => ({
        matches: query === "(prefers-reduced-motion: reduce)",
        media: query,
        onchange: null,
        addListener: vi.fn(),
        removeListener: vi.fn(),
        addEventListener: vi.fn(),
        removeEventListener: vi.fn(),
        dispatchEvent: vi.fn(),
      })),
    });

    try {
      const trackCurriculum: CurriculumMap = {
        schema_version: "1.0",
        description: "Focus test map.",
        nodes: [],
        pathways: [],
        alignment_maps: [],
        degree_tracks: [
          {
            id: "track-a",
            title: "Track Alpha",
            goal: "Alpha goal.",
            non_credential_disclaimer: "Self-study only.",
            foundation_course_ids: [],
            core_course_ids: [],
            advanced_or_queued_course_ids: [],
            hands_on_projects: [],
          },
          {
            id: "track-b",
            title: "Track Beta",
            goal: "Beta goal.",
            non_credential_disclaimer: "Self-study only.",
            foundation_course_ids: [],
            core_course_ids: [],
            advanced_or_queued_course_ids: [],
            hands_on_projects: [],
          },
        ],
      };

      const { container } = render(
        <CourseCatalog
          courses={courses}
          enrollments={[]}
          bookmarks={[]}
          curriculum={trackCurriculum}
          initialTrackId="track-b"
        />,
      );

      const summaries = container.querySelectorAll(
        "details.track-card > summary",
      );
      expect(summaries[1]).toHaveFocus();
      expect(scrollIntoView).toHaveBeenCalledWith({
        behavior: "auto",
        block: "nearest",
      });
    } finally {
      Object.defineProperty(window, "matchMedia", {
        configurable: true,
        value: originalMatchMedia,
      });
    }
  });

  it("scrolls and focuses the matched track summary when switching from a different track group via initialTrackId", async () => {
    const user = userEvent.setup();
    const scrollIntoView = vi.fn();
    Object.defineProperty(Element.prototype, "scrollIntoView", {
      configurable: true,
      value: scrollIntoView,
    });

    const groupSwitchCurriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Cross-group deep-link focus test map.",
      nodes: [],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-foundational-stem-engineering-core",
          title: "Foundational STEM & Quantitative Engineering Core",
          goal: "STEM core.",
          non_credential_disclaimer: "Self-study only.",
          foundation_course_ids: [],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-electrical-computer-engineering",
          title: "Electrical & Computer Engineering",
          goal: "ECE.",
          non_credential_disclaimer: "Self-study only.",
          foundation_course_ids: [],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    const { container, rerender } = render(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={groupSwitchCurriculum}
      />,
    );

    const tracksSection = screen
      .getByRole("heading", { name: "Goal-Driven Degree Tracks" })
      .closest("section")!;
    await user.click(
      within(tracksSection).getByRole("button", {
        name: "Interdisciplinary missions (1)",
      }),
    );
    expect(
      within(tracksSection).queryByText("Electrical & Computer Engineering"),
    ).toBeNull();

    rerender(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={groupSwitchCurriculum}
        initialTrackId="track-electrical-computer-engineering"
      />,
    );

    const summaries = container.querySelectorAll(
      "details.track-card > summary",
    );
    expect(summaries).toHaveLength(2);
    expect(summaries[1]).toHaveFocus();
    expect(scrollIntoView).toHaveBeenCalled();
  });

  it("supports pinning target tracks with summary badges, Pinned targets filter pill, and graceful fallback when unpinning the last track", async () => {
    const user = userEvent.setup();
    const pinnedCurriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Pinned tracks test map.",
      nodes: [
        {
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          domain: "Life sciences",
          level: "Year 1",
          maturity: "partial",
          description: "Cells.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "cell-biology",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "circuits",
          title: "Circuits I",
          domain: "Engineering",
          level: "Year 2",
          maturity: "partial",
          description: "Circuits.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "circuits",
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-custom-mission",
          title: "Custom Mission Track",
          track_group: "mission",
          goal: "Mission goal.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-electrical-computer-engineering",
          title: "Electrical & Computer Engineering",
          track_group: "discipline",
          goal: "Circuits and embedded systems.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: [],
          core_course_ids: ["circuits"],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    const onTogglePinTrack = vi.fn();
    const { rerender } = render(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={pinnedCurriculum}
        pinnedTrackIds={[]}
        onTogglePinTrack={onTogglePinTrack}
      />,
    );

    const tracksSection = screen
      .getByRole("heading", { name: "Goal-Driven Degree Tracks" })
      .closest("section")!;
    const groupBar = within(tracksSection).getByRole("group", {
      name: "Filter degree tracks by type",
    });

    // Explicit track_group drives group counts even for custom mission IDs
    expect(
      within(groupBar).getByRole("button", {
        name: "Interdisciplinary missions (1)",
      }),
    ).toBeInTheDocument();
    expect(
      within(groupBar).getByRole("button", { name: "Discipline degrees (1)" }),
    ).toBeInTheDocument();
    expect(
      within(groupBar).queryByRole("button", { name: /Pinned targets/ }),
    ).toBeNull();

    // Expand ECE track and click Pin target track
    await user.click(
      within(tracksSection).getByText("Electrical & Computer Engineering"),
    );
    const pinBtn = within(tracksSection).getByRole("button", {
      name: "Pin target track for Electrical & Computer Engineering",
    });
    expect(pinBtn).toHaveAttribute("type", "button");
    expect(pinBtn).toHaveAttribute("aria-pressed", "false");
    await user.click(pinBtn);
    expect(onTogglePinTrack).toHaveBeenCalledWith(
      "track-electrical-computer-engineering",
    );

    // Rerender with ECE pinned -> summary shows non-interactive badge, filter pill appears
    rerender(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={pinnedCurriculum}
        pinnedTrackIds={["track-electrical-computer-engineering"]}
        onTogglePinTrack={onTogglePinTrack}
      />,
    );

    const trackCards = Array.from(
      tracksSection.querySelectorAll("details.track-card"),
    ) as HTMLDetailsElement[];
    const eceSummary = trackCards[1].querySelector("summary") as HTMLElement;
    expect(within(eceSummary).getByText("Pinned target")).toBeInTheDocument();
    expect(eceSummary.querySelector("button, a")).toBeNull();

    const pinnedBtn = within(tracksSection).getByRole("button", {
      name: "Pin target track for Electrical & Computer Engineering",
    });
    expect(pinnedBtn).toHaveAttribute("aria-pressed", "true");

    const pinnedFilterBtn = within(groupBar).getByRole("button", {
      name: "Pinned targets (1)",
    });
    await user.click(pinnedFilterBtn);
    expect(pinnedFilterBtn).toHaveAttribute("aria-pressed", "true");
    expect(tracksSection.querySelectorAll("details.track-card")).toHaveLength(
      1,
    );
    expect(
      within(tracksSection).queryByText("Custom Mission Track"),
    ).toBeNull();

    // Unpinning the last pinned track gracefully resets back to "All tracks (2)"
    rerender(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={pinnedCurriculum}
        pinnedTrackIds={[]}
        onTogglePinTrack={onTogglePinTrack}
      />,
    );
    expect(
      within(groupBar).getByRole("button", { name: "All tracks (2)" }),
    ).toHaveAttribute("aria-pressed", "true");
    expect(tracksSection.querySelectorAll("details.track-card")).toHaveLength(
      2,
    );
  });

  it("resets pinned filter on unpinned deep-link, announces pin/unpin in persistent live region, and recovers focus on unpin under pinned filter", async () => {
    const user = userEvent.setup();
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Focus recovery and unpinned deep-link map.",
      nodes: [
        {
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          domain: "Life sciences",
          level: "Year 1",
          maturity: "partial",
          description: "Cells.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "cell-biology",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "circuits",
          title: "Circuits I",
          domain: "Engineering",
          level: "Year 2",
          maturity: "partial",
          description: "Circuits.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "circuits",
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-mission-1",
          title: "Mission One",
          track_group: "mission",
          goal: "Mission 1.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-discipline-1",
          title: "Discipline One",
          track_group: "discipline",
          goal: "Discipline 1.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["circuits"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    let pinnedIds = ["track-mission-1", "track-discipline-1"];
    const { container, rerender } = render(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={curriculum}
        pinnedTrackIds={pinnedIds}
        onTogglePinTrack={(id) => {
          pinnedIds = pinnedIds.includes(id)
            ? pinnedIds.filter((item) => item !== id)
            : [...pinnedIds, id];
          rerender(
            <CourseCatalog
              courses={courses}
              enrollments={[]}
              bookmarks={[]}
              curriculum={curriculum}
              pinnedTrackIds={pinnedIds}
              onTogglePinTrack={() => {}}
            />,
          );
        }}
      />,
    );

    const tracksSection = screen
      .getByRole("heading", { name: "Goal-Driven Degree Tracks" })
      .closest("section")!;
    const actionStatus = tracksSection.querySelector(
      ".track-action-status",
    ) as HTMLElement;
    expect(actionStatus).toHaveAttribute("role", "status");
    expect(actionStatus).not.toHaveAttribute("aria-live");

    // Re-render with live toggle handler that preserves itself
    const togglePin = (id: string) => {
      pinnedIds = pinnedIds.includes(id)
        ? pinnedIds.filter((item) => item !== id)
        : [...pinnedIds, id];
      rerender(
        <CourseCatalog
          courses={courses}
          enrollments={[]}
          bookmarks={[]}
          curriculum={curriculum}
          pinnedTrackIds={pinnedIds}
          onTogglePinTrack={togglePin}
        />,
      );
    };
    rerender(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={curriculum}
        pinnedTrackIds={pinnedIds}
        onTogglePinTrack={togglePin}
      />,
    );

    // Filter to Pinned targets (2), open first track, unpin it -> focus moves to remaining pinned summary
    await user.click(
      within(tracksSection).getByRole("button", { name: "Pinned targets (2)" }),
    );
    await user.click(within(tracksSection).getByText("Mission One"));
    const missionPinBtn = within(tracksSection).getByRole("button", {
      name: "Pin target track for Mission One",
    });
    missionPinBtn.focus();
    await user.click(missionPinBtn);

    expect(actionStatus).toHaveTextContent(
      "Unpinned target track: Mission One.",
    );
    const remainingCard = tracksSection.querySelector(
      "details.track-card",
    ) as HTMLDetailsElement;
    expect(remainingCard.querySelector("summary")).toHaveFocus();

    // Unpin the last remaining pinned track -> filter resets to All tracks and focus moves to All tracks button
    await user.click(within(tracksSection).getByText("Discipline One"));
    const discPinBtn = within(tracksSection).getByRole("button", {
      name: "Pin target track for Discipline One",
    });
    discPinBtn.focus();
    await user.click(discPinBtn);

    expect(actionStatus).toHaveTextContent(
      "Unpinned target track: Discipline One. Showing all 2 tracks.",
    );
    const allTracksBtn = within(tracksSection).getByRole("button", {
      name: "All tracks (2)",
    });
    expect(allTracksBtn).toHaveAttribute("aria-pressed", "true");
    expect(allTracksBtn).toHaveFocus();

    // Deep-link to an unpinned track while pinned filter is active resets group filter to "all"
    pinnedIds = ["track-mission-1"];
    rerender(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={curriculum}
        pinnedTrackIds={pinnedIds}
        onTogglePinTrack={togglePin}
      />,
    );
    await user.click(
      within(tracksSection).getByRole("button", { name: "Pinned targets (1)" }),
    );
    expect(within(tracksSection).queryByText("Discipline One")).toBeNull();

    rerender(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={curriculum}
        pinnedTrackIds={pinnedIds}
        initialTrackId="track-discipline-1"
        onTogglePinTrack={togglePin}
      />,
    );
    expect(allTracksBtn).toHaveAttribute("aria-pressed", "true");
    expect(container.querySelector(".track-filter-status")).toHaveTextContent(
      "Discipline One",
    );
  });

  it("filters degree tracks by keyword across title, goal, and projects, and shows an always-visible Clear filters button when any catalog filter is active", async () => {
    const user = userEvent.setup();
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Keyword filter test map.",
      nodes: [
        {
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          domain: "Life sciences",
          level: "Year 1",
          maturity: "partial",
          description: "Cells.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "cell-biology",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "circuits",
          title: "Circuits I",
          domain: "Engineering",
          level: "Year 2",
          maturity: "partial",
          description: "Circuits.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "circuits",
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-regen",
          title: "Regenerative Medicine & Bioengineering",
          track_group: "mission",
          goal: "Stem cells and polymer scaffolds.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [
            {
              id: "syringe-pump",
              title: "Open Syringe Extruder",
              summary: "Hydrogel printability bench rig.",
              cost_and_sourcing_focus: "Commodity stepper motors.",
              course_ids: ["cell-biology"],
            },
          ],
        },
        {
          id: "track-ece",
          title: "Electrical & Computer Engineering",
          track_group: "discipline",
          goal: "Circuit analysis and embedded control.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["circuits"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    const { container } = render(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={curriculum}
      />,
    );

    // Degree track keyword filter matches project summary/title and shows counts + Clear button
    const trackSearch = screen.getByRole("searchbox", {
      name: "Filter degree tracks",
    });
    expect(
      screen.getByText("Showing 2 of 2 degree tracks"),
    ).toBeInTheDocument();

    await user.type(trackSearch, "Hydrogel");
    expect(
      screen.getByText("Showing 1 of 2 degree tracks"),
    ).toBeInTheDocument();
    const tracksSection = screen
      .getByRole("heading", { name: "Goal-Driven Degree Tracks" })
      .closest("section")!;
    expect(
      within(tracksSection).getByText("Regenerative Medicine & Bioengineering"),
    ).toBeInTheDocument();
    expect(
      within(tracksSection).queryByText("Electrical & Computer Engineering"),
    ).toBeNull();

    // Non-matching query shows empty track message
    await user.clear(trackSearch);
    await user.type(trackSearch, "nonexistent-track-xyz");
    expect(
      screen.getByText("Showing 0 of 2 degree tracks"),
    ).toBeInTheDocument();
    expect(
      within(tracksSection).getByText(
        /No degree tracks match “nonexistent-track-xyz”/,
      ),
    ).toBeInTheDocument();

    await user.click(
      within(tracksSection).getByRole("button", { name: "Clear track search" }),
    );
    expect(trackSearch).toHaveValue("");
    expect(trackSearch).toHaveFocus();
    expect(
      screen.getByText("Showing 2 of 2 degree tracks"),
    ).toBeInTheDocument();

    // Course catalog shows visible Clear filters button even when results are non-empty and restores focus to heading
    expect(screen.queryByRole("button", { name: "Clear filters" })).toBeNull();
    await user.selectOptions(screen.getByLabelText("Domain"), "Engineering");
    expect(
      container.querySelector(".catalog-active-filters"),
    ).toHaveTextContent(/Showing 1 of 2 courses \(1 filter active\)/);
    const clearBtn = screen.getByRole("button", { name: "Clear filters" });
    await user.click(clearBtn);
    expect(screen.getByLabelText("Domain")).toHaveValue("all");
    expect(screen.queryByRole("button", { name: "Clear filters" })).toBeNull();
    expect(
      screen.getByRole("heading", { name: "Course catalog", level: 2 }),
    ).toHaveFocus();
  });

  it("updates track-group pill counts from search-filtered tracks, resets empty track state, focuses initialTrackId after clearing track search, and shows empty catalog availability copy", async () => {
    const user = userEvent.setup();
    const scrollIntoView = vi.fn();
    Object.defineProperty(Element.prototype, "scrollIntoView", {
      configurable: true,
      value: scrollIntoView,
    });
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Remediation coverage map.",
      nodes: [],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-regen",
          title: "Regenerative Medicine & Bioengineering",
          track_group: "mission",
          goal: "Stem cells and hydrogel scaffolds.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-ece",
          title: "Electrical & Computer Engineering",
          track_group: "discipline",
          goal: "Circuit analysis and embedded control.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["circuits"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    // 1. Empty courses array with no active filters shows availability copy without a Clear filters button
    const { container, rerender } = render(
      <CourseCatalog
        courses={[]}
        enrollments={[]}
        bookmarks={[]}
        curriculum={curriculum}
      />,
    );
    expect(
      screen.getByText("No courses are currently available."),
    ).toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "Clear filters" })).toBeNull();

    // 2. Track-group pill counts reflect search-filtered tracks and empty track state provides Reset track filters
    rerender(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={curriculum}
      />,
    );
    const tracksSection = screen
      .getByRole("heading", { name: "Goal-Driven Degree Tracks" })
      .closest("section")!;
    const trackSearch = within(tracksSection).getByRole("searchbox", {
      name: "Filter degree tracks",
    });
    const groupBar = within(tracksSection).getByRole("group", {
      name: "Filter degree tracks by type",
    });

    await user.type(trackSearch, "hydrogel");
    expect(
      within(groupBar).getByRole("button", { name: "All tracks (1)" }),
    ).toBeInTheDocument();
    expect(
      within(groupBar).getByRole("button", {
        name: "Interdisciplinary missions (1)",
      }),
    ).toBeInTheDocument();
    expect(
      within(groupBar).getByRole("button", { name: "Discipline degrees (0)" }),
    ).toBeInTheDocument();

    // Switching to Discipline degrees yields 0 visible tracks with a Reset track filters button
    await user.click(
      within(groupBar).getByRole("button", { name: "Discipline degrees (0)" }),
    );
    const resetTrackBtn = within(tracksSection).getByRole("button", {
      name: "Reset track filters",
    });
    await user.click(resetTrackBtn);
    expect(trackSearch).toHaveValue("");
    expect(trackSearch).toHaveFocus();
    expect(
      within(groupBar).getByRole("button", { name: "All tracks (2)" }),
    ).toHaveAttribute("aria-pressed", "true");

    // 3. initialTrackId scrolls and focuses matched track even when trackSearch previously hid it
    await user.type(trackSearch, "hydrogel");
    expect(
      within(tracksSection).queryByText("Electrical & Computer Engineering"),
    ).toBeNull();

    rerender(
      <CourseCatalog
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        curriculum={curriculum}
        initialTrackId="track-ece"
      />,
    );
    expect(trackSearch).toHaveValue("");
    const summaries = container.querySelectorAll(
      "details.track-card > summary",
    );
    expect(summaries).toHaveLength(2);
    expect(summaries[1]).toHaveFocus();
    expect(scrollIntoView).toHaveBeenCalled();
  });
});
