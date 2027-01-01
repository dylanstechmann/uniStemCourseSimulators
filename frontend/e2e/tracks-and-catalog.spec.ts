import AxeBuilder from "@axe-core/playwright";
import { expect, test, type Page } from "@playwright/test";
import { readFileSync } from "node:fs";

type TrackProject = {
  id: string;
  title: string;
  cost_and_sourcing_focus: string;
};

type DegreeTrack = {
  id: string;
  title: string;
  goal: string;
  non_credential_disclaimer: string;
  foundation_course_ids: string[];
  core_course_ids: string[];
  advanced_or_queued_course_ids: string[];
  hands_on_projects: TrackProject[];
};

type CurriculumNode = {
  id: string;
  package_id: string | null;
};

type ApiCurriculumData = {
  nodes: CurriculumNode[];
  degree_tracks: DegreeTrack[];
};

const curriculum = JSON.parse(
  readFileSync(
    new URL("../../content/curriculum-map.json", import.meta.url),
    "utf8",
  ),
) as { degree_tracks: DegreeTrack[] };

function monitorApiWrites(page: Page) {
  const writes: string[] = [];
  page.on("request", (request) => {
    if (
      request.url().includes("/api/") &&
      !["GET", "HEAD", "OPTIONS"].includes(request.method())
    ) {
      writes.push(`${request.method()} ${request.url()}`);
    }
  });
  return writes;
}

async function expectBasicAccessibility(page: Page) {
  const accessibility = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"])
    .analyze();
  expect(accessibility.violations).toEqual([]);
}

test("goal-driven degree tracks render with disclaimers, keyboard navigation, track filtering, and zero writes", async ({
  page,
}) => {
  const writes = monitorApiWrites(page);
  await page.goto("/");

  const tracksSection = page.locator("section.track-section");
  await expect(
    tracksSection.getByRole("heading", {
      name: "Goal-Driven Degree Tracks",
      exact: true,
    }),
  ).toBeVisible();
  await expect(
    tracksSection.getByText(
      /not HR degree certificates, academic credit, or accredited credentials/i,
    ),
  ).toBeVisible();

  expect(curriculum.degree_tracks).toHaveLength(28);
  const totalProjects = curriculum.degree_tracks.reduce(
    (sum, track) => sum + track.hands_on_projects.length,
    0,
  );
  expect(totalProjects).toBe(83);
  for (const track of curriculum.degree_tracks) {
    await expect(
      tracksSection.locator("summary", { hasText: track.title }),
    ).toBeVisible();
  }

  // Verify Wave 14–21 group filters ("All tracks", "Interdisciplinary missions", "Discipline degrees") and Degree Track keyword search.
  const trackFilterGroup = tracksSection.getByRole("group", {
    name: "Filter degree tracks by type",
  });
  await expect(trackFilterGroup).toBeVisible();
  await expect(
    trackFilterGroup.getByRole("button", { name: "All tracks (28)" }),
  ).toHaveAttribute("aria-pressed", "true");
  await trackFilterGroup
    .getByRole("button", { name: "Discipline degrees (24)" })
    .click();
  await expect(tracksSection.locator("details.track-card")).toHaveCount(24);
  await expect(
    tracksSection.locator("summary", {
      hasText: "Biomedical Engineering (BME)",
    }),
  ).toBeVisible();
  await expect(
    tracksSection.locator("summary", {
      hasText: "Biomedical Imaging, Medical Physics & Quantitative Microscopy",
    }),
  ).toBeVisible();
  await expect(
    tracksSection.locator("summary", {
      hasText: "Geroscience, Epigenetics & Quantitative Aging Biology",
    }),
  ).toBeVisible();
  await expect(
    tracksSection.locator("summary", {
      hasText:
        "Bioanalytical Instrumentation, Proteomics & Biopreservation Engineering",
    }),
  ).toBeVisible();
  await expect(
    tracksSection.locator("summary", {
      hasText: "Plasma Physics, Fusion Energy, High-Vacuum & Cryogenic Systems",
    }),
  ).toBeVisible();
  await expect(
    tracksSection.locator("summary", {
      hasText:
        "Quantitative Neuroscience, Neural Engineering & Brain Longevity",
    }),
  ).toBeVisible();
  await expect(
    tracksSection.locator("summary", {
      hasText: "Computational Engineering, FEA/CFD Multiphysics & RF Systems",
    }),
  ).toBeVisible();
  await expect(
    tracksSection.locator("summary", {
      hasText:
        "Systems Pharmacology, Single-Cell Omics & Longevity Therapeutics",
    }),
  ).toBeVisible();
  await expect(
    tracksSection.locator("summary", {
      hasText: "Real-Time Lab Computing, Polymer Science & Open Biofabrication",
    }),
  ).toBeVisible();
  await trackFilterGroup
    .getByRole("button", { name: "All tracks (28)" })
    .click();
  await expect(tracksSection.locator("details.track-card")).toHaveCount(28);

  // Wave 18–21: Degree Track keyword filter narrows tracks and clears cleanly.
  const trackSearchInput = tracksSection.getByRole("searchbox", {
    name: "Filter degree tracks",
  });
  await trackSearchInput.fill("Halbach");
  await expect(tracksSection.locator("details.track-card")).toHaveCount(1);
  await expect(
    tracksSection.locator("summary", {
      hasText: "Biomedical Imaging, Medical Physics & Quantitative Microscopy",
    }),
  ).toBeVisible();
  await tracksSection
    .getByRole("button", { name: "Clear track search" })
    .click();
  await expect(tracksSection.locator("details.track-card")).toHaveCount(28);

  // Expand the Regenerative Medicine & Bioengineering track via keyboard.
  const regenTrack = curriculum.degree_tracks.find(
    (track) => track.id === "track-regenerative-medicine-bioengineering",
  )!;
  const regenCard = tracksSection.locator("details.track-card", {
    hasText: regenTrack.title,
  });
  const regenSummary = regenCard.locator("summary");
  await regenSummary.focus();
  await page.keyboard.press("Enter");
  await expect(regenCard).toHaveAttribute("open", "");
  await expect(regenCard.getByText(regenTrack.goal)).toBeVisible();
  await expect(
    regenCard.getByText(regenTrack.non_credential_disclaimer),
  ).toBeVisible();
  await expect(
    regenCard.getByRole("heading", { name: "Foundation", exact: true }),
  ).toBeVisible();
  await expect(
    regenCard.getByRole("heading", { name: "Core", exact: true }),
  ).toBeVisible();
  await expect(
    regenCard.getByRole("heading", { name: "Advanced", exact: true }),
  ).toBeVisible();
  await expect(
    regenCard.getByRole("heading", {
      name: "Open-Source & Cost-Reducing Hands-On Projects",
      exact: true,
    }),
  ).toBeVisible();
  await expect(
    regenCard.getByText(regenTrack.hands_on_projects[0].title),
  ).toBeVisible();
  await expect(
    regenCard.getByRole("button", {
      name: `Download study plan (.md) for ${regenTrack.title}`,
    }),
  ).toBeVisible();

  // Wave 17–21: Pin target track -> "Pinned targets (1)" pill -> unpin falls back cleanly to All tracks (28) with zero API writes.
  const pinButton = regenCard.getByRole("button", {
    name: `Pin target track for ${regenTrack.title}`,
  });
  await expect(pinButton).toHaveAttribute("aria-pressed", "false");
  await pinButton.click();
  await expect(pinButton).toHaveAttribute("aria-pressed", "true");
  const pinnedFilterBtn = trackFilterGroup.getByRole("button", {
    name: "Pinned targets (1)",
  });
  await expect(pinnedFilterBtn).toBeVisible();
  await pinnedFilterBtn.click();
  await expect(tracksSection.locator("details.track-card")).toHaveCount(1);
  await pinButton.click();
  await expect(pinButton).toHaveAttribute("aria-pressed", "false");
  await expect(pinnedFilterBtn).toBeHidden();
  await expect(tracksSection.locator("details.track-card")).toHaveCount(28);

  await expectBasicAccessibility(page);

  // Filter catalog from inside the expanded track card.
  const filterButton = regenCard.getByRole("button", {
    name: "Filter catalog to this track",
  });
  await filterButton.click();
  await expect(filterButton).toHaveAttribute("aria-pressed", "true");

  const statusBanner = page.locator(".track-filter-status");
  await expect(statusBanner).toBeVisible();
  await expect(statusBanner).toContainText(regenTrack.title);

  const apiResponse = await page.request.get("/api/v1/curriculum");
  expect(apiResponse.ok()).toBe(true);
  const apiCurriculum = (await apiResponse.json()) as ApiCurriculumData;
  const authoredIds = new Set(
    apiCurriculum.nodes
      .filter((node) => Boolean(node.package_id))
      .map((node) => node.id),
  );
  const regenIds = [
    ...regenTrack.foundation_course_ids,
    ...regenTrack.core_course_ids,
    ...regenTrack.advanced_or_queued_course_ids,
  ];
  const regenAuthoredCount = regenIds.filter((id) =>
    authoredIds.has(id),
  ).length;
  const regenQueuedCount = regenIds.length - regenAuthoredCount;

  await expect(statusBanner).toContainText(
    `Showing ${regenAuthoredCount} of ${regenAuthoredCount} authored course package(s)`,
  );
  if (regenQueuedCount > 0) {
    await expect(statusBanner).toContainText(
      `${regenQueuedCount} queued catalog-only topic(s)`,
    );
  }

  // Newly authored biophysics and nanomedicine packages appear in this track.
  await expect(
    page.locator(".course-grid").getByRole("link", {
      name: "Biophysics",
      exact: true,
    }),
  ).toBeVisible();
  await expect(
    page.locator(".course-grid").getByRole("link", {
      name: "Nanomedicine & Targeted Drug Delivery",
      exact: true,
    }),
  ).toBeVisible();

  // Switch track via the catalog Track select and reset via Show all tracks.
  const trackSelect = page.getByRole("combobox", { name: "Track" });
  await trackSelect.selectOption("track-autonomous-labs-robotics");
  await expect(statusBanner).toContainText(
    "Autonomous Labs, Instrumentation & Robotics",
  );
  await statusBanner.getByRole("button", { name: "Show all tracks" }).click();
  await expect(statusBanner).toBeHidden();
  await expect(trackSelect).toHaveValue("all");

  // Filter catalog by Level and Prerequisites met inside the semantic <search> landmark.
  const searchRegion = page.getByRole("search", { name: "Filter courses" });
  const prereqsMetCheckbox = searchRegion.getByRole("checkbox", {
    name: "Prerequisites met",
  });
  await expect(prereqsMetCheckbox).toBeVisible();
  await prereqsMetCheckbox.check();
  await expect(
    page.locator(".course-grid").getByRole("link", {
      name: "Electrochemistry, Batteries & Facility Energy Storage",
    }),
  ).toBeHidden();
  await prereqsMetCheckbox.uncheck();

  const levelSelect = searchRegion.getByRole("combobox", { name: "Level" });
  await levelSelect.selectOption("Year 4");
  await expect(
    page
      .locator(".course-grid")
      .getByRole("link", { name: "Biophysics", exact: true }),
  ).toBeHidden();
  const clearFiltersBtn = page
    .locator(".catalog-active-filters")
    .getByRole("button", {
      name: "Clear filters",
    });
  await expect(clearFiltersBtn).toBeVisible();
  await clearFiltersBtn.click();
  await expect(levelSelect).toHaveValue("all");

  // Navigate to a Wave 4 course overview and jump to a linked Study Tool.
  await page
    .locator(".course-grid")
    .getByRole("link", { name: "Biophysics", exact: true })
    .click();
  await expect(
    page.getByRole("heading", { name: "Interactive study tools" }),
  ).toBeVisible();
  await page.getByRole("link", { name: "Worm-like chain (WLC) force" }).click();
  await expect(
    page.getByRole("heading", { name: "Worm-like chain (WLC) force" }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Calculate" }).click();
  await expect(
    page.getByRole("img", { name: "Worm-like chain force–extension curve" }),
  ).toBeVisible();
  await page.getByText("View sampled curve values").click();
  await expect(
    page.getByRole("columnheader", { name: "WLC Force (pN)" }),
  ).toBeVisible();
  await expectBasicAccessibility(page);

  // Filter study tools by track and calculate a Wave 4 nuclear calculator.
  await page
    .getByRole("button", { name: /Facilities, Energy & Nuclear/ })
    .click();
  await page
    .getByRole("link", { name: "Six-factor neutron multiplication" })
    .click();
  await page.getByRole("button", { name: "Calculate" }).click();
  await expect(page.getByText("1.00071", { exact: true })).toBeVisible();

  await expectBasicAccessibility(page);

  // Visit Bench practice, filter by domain, and verify Wave 5 protocols load cleanly.
  await page.goto("/#/bench");
  await expect(
    page.getByRole("group", { name: "Filter bench protocols by domain" }),
  ).toBeVisible();
  await page
    .getByRole("button", { name: /Automation, Electronics & Biofab/ })
    .click();
  await expect(
    page.getByRole("link", {
      name: "Bench power bring-up & op-amp amplifier fault triage",
    }),
  ).toBeVisible();
  await expect(
    page.getByRole("link", {
      name: "Extrusion bioprinting printability & UV crosslink verification",
    }),
  ).toBeVisible();
  await expectBasicAccessibility(page);

  expect(writes).toEqual([]);
});

test("hardware bench schematic renders live from server state with WCAG AA compliance and zero mobile overflow", async ({
  page,
}) => {
  await page.goto("/#/bench/electronic-bench-power-and-opamp-triage");
  await expect(
    page.getByRole("heading", {
      name: "Bench power bring-up & op-amp amplifier fault triage",
    }),
  ).toBeVisible({ timeout: 15_000 });
  await page.getByRole("button", { name: "Start run" }).click();
  await expect(
    page.getByRole("img", {
      name: "Synthetic electronics bench & oscilloscope schematic",
    }),
  ).toBeVisible();
  await expectBasicAccessibility(page);

  // Check mobile viewport has zero horizontal overflow on both Study Tool chart & Bench schematic.
  await page.setViewportSize({ width: 390, height: 844 });
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= window.innerWidth,
    ),
  ).toBe(true);

  await page.goto("/#/tools/wlc-polymer-force");
  await page.getByRole("button", { name: "Calculate" }).click();
  await expect(
    page.getByRole("img", { name: "Worm-like chain force–extension curve" }),
  ).toBeVisible();
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= window.innerWidth,
    ),
  ).toBe(true);
});
