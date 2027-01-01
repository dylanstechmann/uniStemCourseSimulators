import { act, fireEvent, render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";
import type { CourseSummary, CurriculumMap, Enrollment } from "../types";
import { MyLearningView } from "./MyLearningView";

const courses: CourseSummary[] = [
  {
    id: "cell-biology",
    title: "Foundations of Cell and Molecular Biology",
    description: "Reason about cells and molecular experiments.",
    domain: "Life sciences",
    level: "Year 1",
    maturity: "partial",
    version: "0.4.0",
    lesson_count: 14,
    limitations: ["Partial package."],
  },
  {
    id: "biophysics",
    title: "Biophysics",
    description: "Quantitative mechanics and transport in living systems.",
    domain: "Life sciences",
    level: "Year 3",
    maturity: "partial",
    version: "0.2.0",
    lesson_count: 12,
    limitations: ["Partial package."],
  },
  {
    id: "circuits",
    title: "Circuits I",
    description: "Analyze linear electrical networks.",
    domain: "Engineering",
    level: "Year 2",
    maturity: "partial",
    version: "0.3.0",
    lesson_count: 10,
    limitations: ["Partial package."],
  },
];

describe("MyLearningView personal study dashboard", () => {
  afterEach(() => {
    vi.useRealTimers();
    vi.restoreAllMocks();
  });

  it("renders summary metrics, version-update alert, enrolled quick-actions, and bookmarked-for-later section", () => {
    const enrollments: Enrollment[] = [
      {
        course_id: "cell-biology",
        content_version: "0.3.0",
        created_at: "2026-01-01T00:00:00Z",
      },
      {
        course_id: "biophysics",
        content_version: "0.2.0",
        created_at: "2026-01-02T00:00:00Z",
      },
    ];
    render(
      <MyLearningView
        courses={courses}
        enrollments={enrollments}
        bookmarks={["cell-biology", "circuits"]}
        hasSession
        needsVersionReview
      />,
    );

    expect(
      screen.getByRole("heading", { name: "My learning", level: 1 }),
    ).toBeInTheDocument();

    const summary = screen.getByLabelText("Learning summary");
    expect(
      within(summary).getByText("Enrolled courses").nextElementSibling,
    ).toHaveTextContent("2");
    expect(
      within(summary).getByText("Bookmarked courses").nextElementSibling,
    ).toHaveTextContent("2");

    expect(screen.getByRole("status")).toHaveTextContent(
      /Version update review needed.*1 enrolled course has a newer content version/,
    );

    const enrolledSection = screen
      .getByRole("heading", { name: "Enrolled courses", level: 2 })
      .closest("section")!;
    const cellCard = within(enrolledSection)
      .getByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      })
      .closest("article")!;
    expect(within(cellCard).getByText("v0.3.0")).toBeInTheDocument();
    expect(
      within(cellCard).getByText("Update available (v0.4.0)"),
    ).toBeInTheDocument();
    expect(within(cellCard).getByText("Bookmarked")).toBeInTheDocument();
    expect(
      within(cellCard).getByRole("link", { name: "Open course" }),
    ).toHaveAttribute("href", "#/course/cell-biology");
    expect(
      within(cellCard).getByRole("link", { name: "Practice gradebook" }),
    ).toHaveAttribute("href", "#/course/cell-biology/gradebook");
    expect(
      within(cellCard).getByRole("link", { name: "Review queue" }),
    ).toHaveAttribute("href", "#/course/cell-biology/review");
    expect(
      within(cellCard).getByRole("link", { name: "Case studio" }),
    ).toHaveAttribute("href", "#/course/cell-biology/cases");

    // Bookmarked for later lists only unenrolled bookmarked courses (circuits, not cell-biology).
    const bookmarkedSection = screen
      .getByRole("heading", { name: "Bookmarked for later", level: 2 })
      .closest("section")!;
    expect(
      within(bookmarkedSection).getByRole("link", { name: "Circuits I" }),
    ).toHaveAttribute("href", "#/course/circuits");
    expect(
      within(bookmarkedSection).getByRole("link", {
        name: "Open course to enroll",
      }),
    ).toHaveAttribute("href", "#/course/circuits");
    expect(
      within(bookmarkedSection).queryByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).not.toBeInTheDocument();
  });

  it("shows guest/sign-in notice when unauthenticated and quiet hint when signed in without bookmarks", () => {
    const { rerender } = render(
      <MyLearningView
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        hasSession={false}
        needsVersionReview={false}
      />,
    );

    expect(
      screen.getByRole("link", { name: "Start a guest session or sign in" }),
    ).toHaveAttribute("href", "#/account");
    expect(screen.getByText(/No enrollments yet\./)).toBeInTheDocument();
    expect(
      screen.queryByRole("heading", { name: "Bookmarked for later" }),
    ).not.toBeInTheDocument();
    expect(screen.queryByRole("status")).not.toBeInTheDocument();

    rerender(
      <MyLearningView
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        hasSession
        needsVersionReview={false}
      />,
    );
    expect(screen.getByText(/Bookmark courses from the/)).toBeInTheDocument();
  });

  it("renders sorted active Degree track progress with native progress bars, prerequisite-ready next courses, and track quick links", () => {
    const extendedCourses: CourseSummary[] = [
      ...courses,
      {
        id: "molecular-biology",
        title: "Molecular Biology",
        description: "Gene expression and regulation.",
        domain: "Life sciences",
        level: "Year 2",
        maturity: "partial",
        version: "0.2.0",
        lesson_count: 10,
        limitations: ["Partial package."],
      },
      {
        id: "biomaterials",
        title: "Biomaterials & Polymer Scaffolds",
        description: "Polymer scaffolds for tissue engineering.",
        domain: "Bioengineering",
        level: "Year 3",
        maturity: "partial",
        version: "0.2.0",
        lesson_count: 12,
        limitations: ["Partial package."],
      },
      {
        id: "embedded-systems",
        title: "Embedded Systems",
        description: "Microcontrollers and real-time sensing.",
        domain: "Engineering",
        level: "Year 3",
        maturity: "partial",
        version: "0.1.0",
        lesson_count: 8,
        limitations: ["Partial package."],
      },
    ];
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Test track curriculum.",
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
          id: "molecular-biology",
          title: "Molecular Biology",
          domain: "Life sciences",
          level: "Year 2",
          maturity: "partial",
          description: "Molecular mechanisms.",
          prerequisites: {
            course_ids: ["cell-biology"],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "Requires cell biology.",
          },
          package_id: "molecular-biology",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "biophysics",
          title: "Biophysics",
          domain: "Life sciences",
          level: "Year 3",
          maturity: "partial",
          description: "Mechanics and transport.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "No course prerequisites.",
          },
          package_id: "biophysics",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "biomaterials",
          title: "Biomaterials & Polymer Scaffolds",
          domain: "Bioengineering",
          level: "Year 3",
          maturity: "partial",
          description: "Scaffolds.",
          prerequisites: {
            course_ids: ["molecular-biology"],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "Requires molecular biology.",
          },
          package_id: "biomaterials",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "queued-bioprinting",
          title: "Tissue Engineering & Bioprinting",
          domain: "Bioengineering",
          level: "Year 4",
          maturity: "catalog-only",
          description: "Queued capstone.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: null,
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
        {
          id: "embedded-systems",
          title: "Embedded Systems",
          domain: "Engineering",
          level: "Year 3",
          maturity: "partial",
          description: "Embedded firmware.",
          prerequisites: {
            course_ids: ["circuits"],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "Requires Circuits I.",
          },
          package_id: "embedded-systems",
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
          goal: "Cell biology to biofabrication.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: ["molecular-biology", "biophysics"],
          advanced_or_queued_course_ids: ["biomaterials", "queued-bioprinting"],
          hands_on_projects: [],
        },
        {
          id: "track-ece",
          title: "Electrical & Computer Engineering",
          goal: "Circuits and embedded systems.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["circuits"],
          core_course_ids: ["embedded-systems"],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-unstarted",
          title: "Unstarted Track",
          goal: "No enrolled courses yet.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["embedded-systems"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };
    const enrollments: Enrollment[] = [
      {
        course_id: "cell-biology",
        content_version: "0.4.0",
        created_at: "2026-01-01T00:00:00Z",
      },
      {
        course_id: "circuits",
        content_version: "0.3.0",
        created_at: "2026-01-02T00:00:00Z",
      },
    ];

    render(
      <MyLearningView
        courses={extendedCourses}
        enrollments={enrollments}
        bookmarks={[]}
        hasSession
        needsVersionReview={false}
        curriculum={curriculum}
      />,
    );

    const tracksSection = screen
      .getByRole("heading", { name: "Degree track progress", level: 2 })
      .closest("section")!;
    const cards = Array.from(
      tracksSection.querySelectorAll("article.learning-track-card"),
    ) as HTMLElement[];

    // Only active tracks (>= 1 enrolled course) shown, sorted by completion % desc (ECE 50% > Regen 20%).
    expect(cards).toHaveLength(2);
    expect(
      within(cards[0]).getByRole("heading", {
        name: "Electrical & Computer Engineering",
        level: 3,
      }),
    ).toBeInTheDocument();
    expect(
      within(cards[1]).getByRole("heading", {
        name: "Regenerative Medicine & Bioengineering",
        level: 3,
      }),
    ).toBeInTheDocument();
    expect(within(tracksSection).queryByText("Unstarted Track")).toBeNull();

    // Verify native <progress> attributes and stage counts on first card (ECE: 1/2)
    const eceProgress = within(cards[0]).getByRole("progressbar", {
      name: "1 of 2 courses enrolled · Foundation 1/1 · Core 0/1 · Advanced 0/0",
    });
    expect(eceProgress.tagName).toBe("PROGRESS");
    expect(eceProgress).toHaveAttribute("value", "1");
    expect(eceProgress).toHaveAttribute("max", "2");
    expect(eceProgress).not.toHaveAttribute("tabindex");
    expect(eceProgress.textContent).toBe("");
    expect(
      within(cards[0]).getByText("Self-study degree track · No credit"),
    ).toBeInTheDocument();

    // Prerequisite-ready next course on ECE: Embedded Systems (circuits is enrolled)
    expect(
      within(cards[0]).getByRole("link", { name: "Embedded Systems" }),
    ).toHaveAttribute("href", "#/course/embedded-systems");

    // Prerequisite-ready next courses on Regen:
    // - Molecular Biology (prereq cell-biology is enrolled) -> INCLUDED
    // - Biophysics (0 prereqs) -> INCLUDED
    // - Biomaterials (prereq molecular-biology NOT enrolled) -> EXCLUDED
    // - Tissue Engineering & Bioprinting (catalog-only, package_id null) -> EXCLUDED
    const regenNext = cards[1].querySelector(
      ".learning-next-courses",
    ) as HTMLElement;
    expect(
      within(regenNext).getByRole("link", { name: "Molecular Biology" }),
    ).toHaveAttribute("href", "#/course/molecular-biology");
    expect(
      within(regenNext).getByRole("link", { name: "Biophysics" }),
    ).toHaveAttribute("href", "#/course/biophysics");
    expect(
      within(regenNext).queryByRole("link", {
        name: "Biomaterials & Polymer Scaffolds",
      }),
    ).toBeNull();
    expect(
      within(regenNext).queryByText("Tissue Engineering & Bioprinting"),
    ).toBeNull();

    // Quick-action links with unique disambiguated accessible names
    expect(
      within(cards[1]).getByRole("link", {
        name: "Open track: Regenerative Medicine & Bioengineering",
      }),
    ).toHaveAttribute("href", "#/courses?track=track-regen");
    expect(
      within(cards[1]).getByRole("link", {
        name: "Track study tools for Regenerative Medicine & Bioengineering",
      }),
    ).toHaveAttribute("href", "#/tools?track=track-regen");
    expect(
      within(cards[1]).getByRole("link", {
        name: "Track bench labs for Regenerative Medicine & Bioengineering",
      }),
    ).toHaveAttribute("href", "#/bench?track=track-regen");
  });

  it("shows a compact prompt to explore self-study degree tracks when enrolled in 0 track courses", () => {
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Empty progress map.",
      nodes: [],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-ece",
          title: "Electrical & Computer Engineering",
          goal: "Circuits.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["circuits"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    render(
      <MyLearningView
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        hasSession
        needsVersionReview={false}
        curriculum={curriculum}
      />,
    );

    const tracksSection = screen
      .getByRole("heading", { name: "Degree track progress", level: 2 })
      .closest("section")!;
    expect(
      within(tracksSection).getByRole("link", {
        name: "Explore self-study degree tracks",
      }),
    ).toHaveAttribute("href", "#/courses");
  });

  it("shows pinned target tracks at 0 enrollments sorted first, supports unpinning, and downloads track study plan (.md) with live status feedback", async () => {
    const user = userEvent.setup();
    const createObjectURL = vi.fn(() => "blob:learning-track-plan");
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

    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Pinned tracks dashboard test.",
      nodes: [
        {
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          domain: "Life sciences",
          level: "Year 1",
          maturity: "partial",
          description: "Starter course.",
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
          goal: "Cell biology to biofabrication.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-ece",
          title: "Electrical & Computer Engineering",
          goal: "Circuits and embedded systems.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["circuits"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    const onTogglePinTrack = vi.fn();
    try {
      render(
        <MyLearningView
          courses={courses}
          enrollments={[
            {
              course_id: "circuits",
              content_version: "0.3.0",
              created_at: "2026-01-01T00:00:00Z",
            },
          ]}
          bookmarks={[]}
          hasSession
          needsVersionReview={false}
          curriculum={curriculum}
          pinnedTrackIds={["track-regen"]}
          onTogglePinTrack={onTogglePinTrack}
        />,
      );

      // Summary shows Pinned tracks count alongside Enrolled & Bookmarked
      const summary = screen.getByLabelText("Learning summary");
      expect(
        within(summary).getByText("Pinned tracks").nextElementSibling,
      ).toHaveTextContent("1");

      const tracksSection = screen
        .getByRole("heading", { name: "Degree track progress", level: 2 })
        .closest("section")!;
      const cards = Array.from(
        tracksSection.querySelectorAll("article.learning-track-card"),
      ) as HTMLElement[];

      // Pinned track (0% enrolled) sorts ahead of unpinned track (100% enrolled)
      expect(cards).toHaveLength(2);
      expect(
        within(cards[0]).getByRole("heading", {
          name: "Regenerative Medicine & Bioengineering",
          level: 3,
        }),
      ).toBeInTheDocument();
      const trackHeader = cards[0].querySelector(
        ".learning-track-header",
      ) as HTMLElement;
      expect(
        within(trackHeader).getByText("Pinned target"),
      ).toBeInTheDocument();
      // Starter course is immediately recommended at 0 enrollments
      expect(
        within(cards[0]).getByRole("link", {
          name: "Foundations of Cell and Molecular Biology",
        }),
      ).toHaveAttribute("href", "#/course/cell-biology");

      // Toggle pin button calls callback with track id
      const pinBtn = within(cards[0]).getByRole("button", {
        name: "Pin target track for Regenerative Medicine & Bioengineering",
      });
      expect(pinBtn).toHaveAttribute("aria-pressed", "true");
      await user.click(pinBtn);
      expect(onTogglePinTrack).toHaveBeenCalledWith("track-regen");

      // Single persistent live region for Download study plan (.md) without redundant aria-live
      const statusRegions = within(tracksSection).getAllByRole("status");
      expect(statusRegions).toHaveLength(1);
      expect(statusRegions[0]).not.toHaveAttribute("aria-live");
      expect(
        statusRegions[0].querySelector('[aria-live], [role="status"]'),
      ).toBeNull();

      const downloadBtn = within(cards[0]).getByRole("button", {
        name: "Download study plan (.md) for Regenerative Medicine & Bioengineering",
      });
      vi.useFakeTimers();
      act(() => {
        fireEvent.click(downloadBtn);
      });
      expect(createObjectURL).toHaveBeenCalledTimes(1);
      expect(clickSpy).toHaveBeenCalledTimes(1);
      expect(downloadBtn).toHaveAttribute("data-downloaded", "");
      expect(statusRegions[0]).toHaveTextContent(
        "Downloaded study plan for Regenerative Medicine & Bioengineering",
      );

      const blobArg = (createObjectURL.mock.calls[0] as unknown[])[0] as Blob;
      // Clears after 2000ms
      act(() => {
        vi.advanceTimersByTime(2000);
      });
      expect(statusRegions[0]).toHaveTextContent("");
      expect(downloadBtn).not.toHaveAttribute("data-downloaded");

      // Failed download persists past 2000ms
      createObjectURL.mockImplementationOnce(() => {
        throw new Error("Blob blocked");
      });
      act(() => {
        fireEvent.click(downloadBtn);
      });
      expect(downloadBtn).toHaveAttribute("data-failed", "");
      expect(statusRegions[0]).toHaveTextContent(
        "Download failed for Regenerative Medicine & Bioengineering",
      );
      act(() => {
        vi.advanceTimersByTime(5000);
      });
      expect(statusRegions[0]).toHaveTextContent(
        "Download failed for Regenerative Medicine & Bioengineering",
      );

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
        "- [ ] Foundations of Cell and Molecular Biology",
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

  it("ignores stale pinned track IDs in summary count, keeps persistent live region mounted, and recovers focus on unpin", async () => {
    const user = userEvent.setup();
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Unpin focus recovery test map.",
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
          goal: "Cell biology.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-ece",
          title: "Electrical & Computer Engineering",
          goal: "Circuits.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["circuits"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    // Stale pinned IDs do not inflate Pinned tracks count even when degree_tracks is absent
    const { rerender } = render(
      <MyLearningView
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        hasSession
        needsVersionReview={false}
        curriculum={null}
        pinnedTrackIds={["track-stale"]}
      />,
    );
    const summaryNoTracks = screen.getByLabelText("Learning summary");
    expect(within(summaryNoTracks).queryByText("Pinned tracks")).toBeNull();

    // Also 0 when curriculum has degree_tracks that do not match the stale ID
    let pinnedIds = ["track-stale", "track-regen", "track-ece"];
    const handleToggle = (id: string) => {
      pinnedIds = pinnedIds.includes(id)
        ? pinnedIds.filter((item) => item !== id)
        : [...pinnedIds, id];
      rerender(
        <MyLearningView
          courses={courses}
          enrollments={[]}
          bookmarks={[]}
          hasSession
          needsVersionReview={false}
          curriculum={curriculum}
          pinnedTrackIds={pinnedIds}
          onTogglePinTrack={handleToggle}
        />,
      );
    };
    rerender(
      <MyLearningView
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        hasSession
        needsVersionReview={false}
        curriculum={curriculum}
        pinnedTrackIds={pinnedIds}
        onTogglePinTrack={handleToggle}
      />,
    );
    expect(
      within(screen.getByLabelText("Learning summary")).getByText(
        "Pinned tracks",
      ).nextElementSibling,
    ).toHaveTextContent("2");
    expect(
      screen.getByText(/Pinned target tracks are stored only in this browser/),
    ).toBeInTheDocument();

    // Unpinning the first 0-enrollment track moves focus to the next remaining card's pin button
    const ecePinBtn = screen.getByRole("button", {
      name: "Pin target track for Electrical & Computer Engineering",
    });
    ecePinBtn.focus();
    await user.click(ecePinBtn);

    const regenPinBtn = screen.getByRole("button", {
      name: "Pin target track for Regenerative Medicine & Bioengineering",
    });
    expect(regenPinBtn).toHaveFocus();

    const tracksSection = screen
      .getByRole("heading", { name: "Degree track progress", level: 2 })
      .closest("section")!;
    const persistentStatus = within(tracksSection).getByRole("status");
    expect(persistentStatus).toHaveTextContent(
      "Unpinned target track: Electrical & Computer Engineering",
    );

    // Unpinning the last remaining 0-enrollment card keeps live region mounted and moves focus to empty-state link
    await user.click(regenPinBtn);
    expect(persistentStatus).toBeInTheDocument();
    expect(persistentStatus).toHaveTextContent(
      "Unpinned target track: Regenerative Medicine & Bioengineering",
    );
    expect(
      screen.getByRole("link", { name: "Explore self-study degree tracks" }),
    ).toHaveFocus();
  });

  it("renders native reading progress bars and non-interactive card-state badges from learningSummary", () => {
    const extendedCourses: CourseSummary[] = [
      ...courses,
      {
        id: "thermodynamics",
        title: "Thermodynamics",
        description: "Heat, work, and entropy.",
        domain: "Physics",
        level: "Year 2",
        maturity: "partial",
        version: "0.2.0",
        lesson_count: 8,
        limitations: ["Partial package."],
      },
      {
        id: "optics",
        title: "Optics",
        description: "Wave and geometric optics.",
        domain: "Physics",
        level: "Year 3",
        maturity: "partial",
        version: "0.2.0",
        lesson_count: 6,
        limitations: ["Partial package."],
      },
    ];
    const enrollments: Enrollment[] = [
      {
        course_id: "cell-biology",
        content_version: "0.4.0",
        created_at: "2026-01-01T00:00:00Z",
      },
      {
        course_id: "biophysics",
        content_version: "0.2.0",
        created_at: "2026-01-02T00:00:00Z",
      },
      {
        course_id: "circuits",
        content_version: "0.3.0",
        created_at: "2026-01-03T00:00:00Z",
      },
      {
        course_id: "thermodynamics",
        content_version: "0.2.0",
        created_at: "2026-01-04T00:00:00Z",
      },
      {
        course_id: "optics",
        content_version: "0.2.0",
        created_at: "2026-01-05T00:00:00Z",
      },
    ];
    render(
      <MyLearningView
        courses={extendedCourses}
        enrollments={enrollments}
        learningSummary={{
          "cell-biology": {
            course_id: "cell-biology",
            completed_lessons: 3,
            total_lessons: 14,
            due_cards: 14,
            new_cards: 0,
            scheduled_cards: 6,
            total_cards: 20,
            attempted_questions: 5,
            total_questions: 24,
            provisional_mastered_objectives: 2,
            total_objectives: 6,
            next_lesson_id: "cell-biology-4",
            next_lesson_title: "Membrane trafficking",
          },
          biophysics: {
            course_id: "biophysics",
            completed_lessons: 12,
            total_lessons: 12,
            due_cards: 0,
            new_cards: 0,
            scheduled_cards: 10,
            total_cards: 10,
            attempted_questions: 8,
            total_questions: 16,
            provisional_mastered_objectives: 0,
            total_objectives: 5,
            next_lesson_id: null,
            next_lesson_title: null,
          },
          circuits: {
            course_id: "circuits",
            completed_lessons: 1,
            total_lessons: 10,
            due_cards: 0,
            new_cards: 0,
            scheduled_cards: 0,
            total_cards: 0,
            attempted_questions: 0,
            total_questions: 0,
            provisional_mastered_objectives: 0,
            total_objectives: 0,
            next_lesson_id: "circuits-2",
            next_lesson_title: "Node-voltage analysis",
          },
          thermodynamics: {
            course_id: "thermodynamics",
            completed_lessons: 2,
            total_lessons: 8,
            due_cards: 0,
            new_cards: 12,
            scheduled_cards: 0,
            total_cards: 12,
            attempted_questions: 1,
            total_questions: 10,
            next_lesson_id: "thermodynamics-3",
            next_lesson_title: "Carnot cycles",
          },
          optics: {
            course_id: "optics",
            completed_lessons: 1,
            total_lessons: 6,
            due_cards: 1,
            new_cards: 4,
            scheduled_cards: 2,
            total_cards: 7,
            attempted_questions: 2,
            total_questions: 8,
            next_lesson_id: "optics-2",
            next_lesson_title: "Thin-lens imaging",
          },
        }}
        bookmarks={[]}
        hasSession
        needsVersionReview={false}
      />,
    );

    const enrolledSection = screen
      .getByRole("heading", { name: "Enrolled courses", level: 2 })
      .closest("section")!;

    // Start daily review CTA reflects aggregated due count (14 + 1 = 15 due)
    expect(
      within(enrolledSection).getByRole("link", {
        name: "Start daily review (15 due)",
      }),
    ).toHaveAttribute("href", "#/review");

    // Strictly one link matches the course title (badge is a non-interactive <span>, no collision)
    const cellLinks = within(enrolledSection).getAllByRole("link", {
      name: /Foundations of Cell/,
    });
    expect(cellLinks).toHaveLength(1);

    // 1. Course with due cards only shows native <progress>, practice attempts, Continue reading link, is-due <span>, and Review queue link
    const cellCard = cellLinks[0].closest("article")!;
    expect(
      within(cellCard).getByText("3 / 14 lessons marked read"),
    ).toBeInTheDocument();
    expect(
      within(cellCard).getByText("5 / 24 practice items attempted"),
    ).toBeInTheDocument();
    const cellObjectives = within(cellCard).getByText(
      "2 / 6 objective practice indicators met (provisional)",
    );
    expect(cellObjectives).toHaveClass("learning-objectives-meta");
    expect(
      within(cellCard).getByRole("link", {
        name: "Continue reading: Membrane trafficking",
      }),
    ).toHaveAttribute("href", "#/course/cell-biology/lesson/cell-biology-4");
    const cellBar = within(cellCard).getByRole("progressbar", {
      name: "Foundations of Cell and Molecular Biology: 3 / 14 lessons marked read",
    });
    expect(cellBar.tagName).toBe("PROGRESS");
    expect(cellBar).toHaveAttribute("value", "3");
    expect(cellBar).toHaveAttribute("max", "14");
    const cellBadge = within(cellCard).getByText("14 cards due");
    expect(cellBadge.tagName).toBe("SPAN");
    expect(cellBadge).toHaveClass("learning-due-badge", "is-due");
    expect(
      within(cellCard).getByRole("link", { name: "Review queue" }),
    ).toHaveAttribute("href", "#/course/cell-biology/review");

    // 2. Course with 0 due and 0 new cards (all scheduled) shows caught-up <span>
    const bioCard = within(enrolledSection)
      .getByRole("link", { name: "Biophysics" })
      .closest("article")!;
    expect(
      within(bioCard).getByText("12 / 12 lessons marked read"),
    ).toBeInTheDocument();
    expect(
      within(bioCard).getByText(
        "0 / 5 objective practice indicators met (provisional)",
      ),
    ).toBeInTheDocument();
    const bioBadge = within(bioCard).getByText("All scheduled cards caught up");
    expect(bioBadge.tagName).toBe("SPAN");
    expect(bioBadge).toHaveClass("learning-due-badge", "is-caught-up");

    // 3. Course with 0 total cards renders progress bar without due-card badge
    const circuitsCard = within(enrolledSection)
      .getByRole("link", { name: "Circuits I" })
      .closest("article")!;
    expect(
      within(circuitsCard).getByText("1 / 10 lessons marked read"),
    ).toBeInTheDocument();
    expect(
      within(circuitsCard).queryByText(/practice items attempted/),
    ).toBeNull();
    expect(
      within(circuitsCard).queryByText(/objective practice indicators met/),
    ).toBeNull();
    expect(
      within(circuitsCard).getByRole("link", {
        name: "Continue reading: Node-voltage analysis",
      }),
    ).toHaveAttribute("href", "#/course/circuits/lesson/circuits-2");
    expect(
      within(circuitsCard).queryByText(/cards due|new card|caught up/i),
    ).toBeNull();

    // 4. Course with only new unreviewed cards renders is-new <span>
    const thermoCard = within(enrolledSection)
      .getByRole("link", { name: "Thermodynamics" })
      .closest("article")!;
    const thermoBadge = within(thermoCard).getByText("12 new cards");
    expect(thermoBadge.tagName).toBe("SPAN");
    expect(thermoBadge).toHaveClass("learning-due-badge", "is-new");

    // 5. Course with both due and new cards renders combined is-due <span>
    const opticsCard = within(enrolledSection)
      .getByRole("link", { name: "Optics" })
      .closest("article")!;
    const opticsBadge = within(opticsCard).getByText("1 card due · 4 new");
    expect(opticsBadge.tagName).toBe("SPAN");
    expect(opticsBadge).toHaveClass("learning-due-badge", "is-due");
  });

  it("shows a non-blocking status notice when summaryUnavailable is true while still rendering enrolled cards", () => {
    const enrollments: Enrollment[] = [
      {
        course_id: "cell-biology",
        content_version: "0.4.0",
        created_at: "2026-01-01T00:00:00Z",
      },
    ];
    const { rerender } = render(
      <MyLearningView
        courses={courses}
        enrollments={enrollments}
        summaryUnavailable
        bookmarks={[]}
        hasSession
        needsVersionReview={false}
      />,
    );

    const enrolledSection = screen
      .getByRole("heading", { name: "Enrolled courses", level: 2 })
      .closest("section")!;
    expect(within(enrolledSection).getByRole("status")).toHaveTextContent(
      "Per-course reading and review counts are temporarily unavailable.",
    );
    expect(
      within(enrolledSection).getByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).toBeInTheDocument();

    // Omitted when there are no enrolled courses
    rerender(
      <MyLearningView
        courses={courses}
        enrollments={[]}
        summaryUnavailable
        bookmarks={[]}
        hasSession
        needsVersionReview={false}
      />,
    );
    expect(
      screen.queryByText(
        "Per-course reading and review counts are temporarily unavailable.",
      ),
    ).toBeNull();
  });

  it("shows Open daily review CTA when only new cards exist and hides CTA when all cards are caught up", () => {
    const enrollments: Enrollment[] = [
      {
        course_id: "cell-biology",
        content_version: "0.4.0",
        created_at: "2026-01-01T00:00:00Z",
      },
    ];
    const { rerender } = render(
      <MyLearningView
        courses={courses}
        enrollments={enrollments}
        learningSummary={{
          "cell-biology": {
            course_id: "cell-biology",
            completed_lessons: 0,
            total_lessons: 14,
            due_cards: 0,
            new_cards: 6,
            scheduled_cards: 0,
            total_cards: 6,
            attempted_questions: 0,
            total_questions: 10,
            next_lesson_id: "cell-biology-1",
            next_lesson_title: "What counts as evidence",
          },
        }}
        bookmarks={[]}
        hasSession
        needsVersionReview={false}
      />,
    );
    expect(
      screen.getByRole("link", { name: "Open daily review" }),
    ).toHaveAttribute("href", "#/review");

    rerender(
      <MyLearningView
        courses={courses}
        enrollments={enrollments}
        learningSummary={{
          "cell-biology": {
            course_id: "cell-biology",
            completed_lessons: 14,
            total_lessons: 14,
            due_cards: 0,
            new_cards: 0,
            scheduled_cards: 6,
            total_cards: 6,
            attempted_questions: 10,
            total_questions: 10,
            next_lesson_id: null,
            next_lesson_title: null,
          },
        }}
        bookmarks={[]}
        hasSession
        needsVersionReview={false}
      />,
    );
    expect(screen.queryByRole("link", { name: /daily review/i })).toBeNull();
  });
});

describe("MyLearningView study portfolio export", () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  function stubDownload() {
    const createObjectURL = vi.fn(() => "blob:portfolio");
    const revokeObjectURL = vi.fn();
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
    vi.spyOn(HTMLAnchorElement.prototype, "click").mockImplementation(() => {});
    let capturedAnchor: HTMLAnchorElement | null = null;
    const originalAppend = document.body.append.bind(document.body);
    vi.spyOn(document.body, "append").mockImplementation((...nodes) => {
      for (const node of nodes) {
        if (node instanceof HTMLAnchorElement) capturedAnchor = node;
      }
      originalAppend(...nodes);
    });
    return {
      createObjectURL,
      getAnchor: () => capturedAnchor as HTMLAnchorElement | null,
      restore: () => {
        Object.defineProperty(URL, "createObjectURL", {
          configurable: true,
          value: originalCreate,
        });
        Object.defineProperty(URL, "revokeObjectURL", {
          configurable: true,
          value: originalRevoke,
        });
      },
    };
  }

  it("downloads a Markdown study portfolio with live-region feedback from existing props", async () => {
    const user = userEvent.setup();
    const stub = stubDownload();
    try {
      const { container } = render(
        <MyLearningView
          courses={courses}
          enrollments={[
            {
              course_id: "cell-biology",
              content_version: "0.3.0",
              created_at: "2026-01-01T00:00:00Z",
            },
          ]}
          learningSummary={{
            "cell-biology": {
              course_id: "cell-biology",
              completed_lessons: 3,
              total_lessons: 14,
              due_cards: 4,
              new_cards: 2,
              scheduled_cards: 8,
              total_cards: 14,
              attempted_questions: 5,
              total_questions: 20,
              provisional_mastered_objectives: 2,
              total_objectives: 6,
              next_lesson_id: "cell-biology-4",
              next_lesson_title: "Controls and confounders",
            },
          }}
          bookmarks={["circuits"]}
          hasSession
          needsVersionReview={false}
          curriculum={{
            schema_version: "1.0",
            description: "Portfolio export fixture.",
            nodes: [],
            pathways: [],
            alignment_maps: [],
            degree_tracks: [
              {
                id: "track-regen",
                title: "Regenerative Medicine & Bioengineering",
                goal: "Cell biology to biofabrication.",
                non_credential_disclaimer: "Self-study planning track only.",
                foundation_course_ids: ["cell-biology"],
                core_course_ids: [],
                advanced_or_queued_course_ids: [],
                hands_on_projects: [],
              },
            ],
          }}
          pinnedTrackIds={["track-regen"]}
        />,
      );

      const button = screen.getByRole("button", {
        name: "Download portfolio (.md)",
      });
      await user.click(button);

      expect(stub.createObjectURL).toHaveBeenCalledTimes(1);
      const blob = (stub.createObjectURL.mock.calls[0] as unknown[])[0] as Blob;
      expect(blob.type).toBe("text/markdown;charset=utf-8");
      expect(stub.getAnchor()?.download).toBe(
        "uniStemCourseSimulators-study-portfolio.md",
      );

      const status = container.querySelector(
        ".portfolio-status",
      ) as HTMLElement;
      expect(status).toHaveAttribute("aria-live", "polite");
      expect(status).toHaveAttribute("data-state", "downloaded");
      expect(status).toHaveTextContent(
        "Downloaded study portfolio as Markdown.",
      );
      expect(button).toHaveAttribute("data-downloaded", "");

      const markdown = await new Promise<string>((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(String(reader.result));
        reader.onerror = () => reject(reader.error);
        reader.readAsText(blob);
      });
      expect(markdown).toContain("# uniStemCourseSimulators — Study Portfolio");
      expect(markdown).toContain("not an academic transcript");
      expect(markdown).toContain("### Regenerative Medicine & Bioengineering");
      expect(markdown).toContain(
        "- **Reading progress:** 3 / 14 lessons marked read (21%)",
      );
      expect(markdown).toContain(
        "- **Next lesson:** Controls and confounders (`cell-biology-4`)",
      );
      expect(markdown).toContain("## Bookmarked for later");
      expect(markdown).toContain("- Circuits I (`circuits`)");
    } finally {
      stub.restore();
    }
  });

  it("keeps a failure message in the live region when the download cannot be created", async () => {
    const user = userEvent.setup();
    const originalCreate = URL.createObjectURL;
    Object.defineProperty(URL, "createObjectURL", {
      configurable: true,
      value: vi.fn(() => {
        throw new Error("Blob blocked");
      }),
    });
    vi.spyOn(console, "warn").mockImplementation(() => {});
    try {
      const { container } = render(
        <MyLearningView
          courses={courses}
          enrollments={[]}
          bookmarks={[]}
          hasSession
          needsVersionReview={false}
        />,
      );
      const button = screen.getByRole("button", {
        name: "Download portfolio (.md)",
      });
      await user.click(button);
      const status = container.querySelector(
        ".portfolio-status",
      ) as HTMLElement;
      expect(status).toHaveAttribute("data-state", "failed");
      expect(status).toHaveTextContent("Download failed");
      expect(button).toHaveAttribute("data-failed", "");
    } finally {
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: originalCreate,
      });
    }
  });
});
