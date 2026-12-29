import AxeBuilder from "@axe-core/playwright";
import { expect, test, type Page } from "@playwright/test";
import { readFileSync } from "node:fs";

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

async function expectWcagAA(page: Page) {
  const accessibility = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"])
    .analyze();
  expect(accessibility.violations).toEqual([]);
}

async function deleteGuestSession(page: Page) {
  if (!page.url().startsWith("http")) return;
  const deletionStatus = await page.evaluate(async () => {
    const sessionResponse = await fetch("/api/v1/auth/session");
    if (!sessionResponse.ok) return null;
    const session = (await sessionResponse.json()) as {
      user: unknown;
      csrf_token: string | null;
    };
    if (!session.user || !session.csrf_token) return null;
    const deletion = await fetch("/api/v1/learner", {
      method: "DELETE",
      headers: { "X-CSRF-Token": session.csrf_token },
    });
    return deletion.status;
  });
  if (deletionStatus !== null) {
    expect(deletionStatus).toBe(204);
  }
}

test("Study Tools URL preset link auto-calculates WLC curve with zero API writes and WCAG AA compliance", async ({
  page,
}) => {
  const writes = monitorApiWrites(page);

  await page.goto(
    "/#/tools/wlc-polymer-force?temperature=310&persistenceLength=50&contourLength=1000&extension=750",
  );
  await expect(
    page.getByRole("heading", {
      name: "Worm-like chain (WLC) force",
      exact: true,
    }),
  ).toBeVisible({ timeout: 15_000 });

  await expect(
    page.getByRole("spinbutton", { name: "Temperature T (K)" }),
  ).toHaveValue("310");
  await expect(
    page.getByRole("spinbutton", { name: "End-to-end extension z (nm)" }),
  ).toHaveValue("750");

  await expect(page.locator(".tool-results")).toBeVisible();
  await expect(page.locator('svg[role="img"]').first()).toBeVisible();
  await expect(
    page.getByRole("button", { name: "Copy preset link", exact: true }),
  ).toBeVisible();

  await expectWcagAA(page);
  expect(writes).toEqual([]);
});

test("Bench Practice replay link hydrates AFM protocol, renders schematic, and exposes completed debrief exports", async ({
  page,
}) => {
  await page.goto(
    "/#/bench/afm-indentation-and-cell-traction-triage?seed=42&mode=guided",
  );
  await expect(
    page.getByRole("heading", {
      name: "AFM nanoindentation & cell-traction mechanobiology triage",
      exact: true,
    }),
  ).toBeVisible({ timeout: 15_000 });

  await expect(page.getByLabel("Replay seed (optional)")).toHaveValue("42");
  await expect(page.getByRole("combobox", { name: "Mode" })).toHaveValue(
    "guided",
  );

  await page.getByRole("button", { name: "Start run", exact: true }).click();
  await expect(
    page.getByRole("button", { name: "Copy replay link", exact: true }),
  ).toBeVisible();
  await expect(page.locator(".bench-schematic svg")).toBeVisible();

  const actionSelect = page.getByRole("combobox", { name: "Action" });
  const doItButton = page.getByRole("button", { name: "Do it", exact: true });
  const logEntries = page.locator(".bench-log > li");

  await actionSelect.selectOption("align_laser_and_thermal_tune");
  await doItButton.click();
  await expect(logEntries).toHaveCount(1);

  await actionSelect.selectOption("verify_invols_on_glass");
  await doItButton.click();
  await expect(logEntries).toHaveCount(2);

  await actionSelect.selectOption("measure_cell_gel_indentation");
  await page
    .getByRole("spinbutton", { name: "Target indentation depth (nm)" })
    .fill("600");
  await doItButton.click();
  await expect(logEntries).toHaveCount(3);

  await actionSelect.selectOption("recalibrate_invols_on_glass");
  await doItButton.click();
  await expect(logEntries).toHaveCount(4);

  await actionSelect.selectOption("retract_and_park_piezo_head");
  await doItButton.click();
  await expect(logEntries).toHaveCount(5);

  await actionSelect.selectOption("submit_afm_diagnosis");
  await doItButton.click();

  await expect(page.locator("#debrief-title")).toBeVisible();
  await expect(
    page.getByRole("button", {
      name: "Copy debrief (Markdown)",
      exact: true,
    }),
  ).toBeVisible();
  await expect(
    page.getByRole("button", {
      name: "Download debrief (.json)",
      exact: true,
    }),
  ).toBeVisible();

  await expectWcagAA(page);
});

test("Persisted accessibility preferences, lesson TOC/sequence, Review Queue Focus Mode, Gradebook filter, and Case Studio Markdown export", async ({
  page,
}) => {
  try {
    await page.goto("/#/account");
    await page
      .getByRole("button", { name: "Start guest session", exact: true })
      .click();
    await expect(
      page.getByRole("heading", { name: "Guest session", exact: true }),
    ).toBeVisible({ timeout: 15_000 });

    const largerTextBtn = page.getByRole("button", {
      name: "Larger text",
      exact: true,
    });
    const higherContrastBtn = page.getByRole("button", {
      name: "Higher contrast",
      exact: true,
    });
    await largerTextBtn.click();
    await higherContrastBtn.click();
    await expect(largerTextBtn).toHaveAttribute("aria-pressed", "true");
    await expect(higherContrastBtn).toHaveAttribute("aria-pressed", "true");

    await page.reload();
    await expect(largerTextBtn).toHaveAttribute("aria-pressed", "true");
    await expect(higherContrastBtn).toHaveAttribute("aria-pressed", "true");

    // Enroll in physics-em and verify lesson TOC + Prev/Next sequence navigation
    await page.goto("/#/course/physics-em");
    await page
      .getByRole("button", { name: "Enroll in partial course", exact: true })
      .click();
    await expect(page.getByText("Enrolled", { exact: true })).toBeVisible({
      timeout: 20_000,
    });

    await page
      .getByRole("navigation", { name: "Lessons", exact: true })
      .getByRole("link")
      .first()
      .click();
    await expect(
      page.getByRole("heading", {
        name: "Electric fields, potential, and capacitance",
        level: 2,
      }),
    ).toBeVisible();

    const tocNav = page.getByRole("navigation", {
      name: "On this page",
      exact: true,
    });
    await expect(tocNav).toBeVisible();
    const lesson1Hash = await page.evaluate(() => window.location.hash);
    await tocNav.getByRole("button").first().click();
    expect(await page.evaluate(() => window.location.hash)).toBe(lesson1Hash);

    const sequenceNav = page.getByRole("navigation", {
      name: "Lesson sequence",
      exact: true,
    });
    await expect(sequenceNav).toBeVisible();
    await sequenceNav.locator("a.lesson-sequence-next").click();
    await expect(page).toHaveURL(
      /#\/course\/physics-em\/lesson\/physics-em-2$/,
    );
    await expect(
      page.getByRole("heading", {
        name: "Current, resistance, and RC transients",
        level: 2,
      }),
    ).toBeVisible();

    // Review Queue: progress bar + Focus mode card + keyboard shortcut legend
    await page.goto("/#/course/physics-em/review");
    await expect(
      page.getByRole("heading", {
        name: "Spaced retrieval review",
        exact: true,
      }),
    ).toBeVisible();
    await expect(page.locator(".review-queue-progress progress")).toBeVisible();
    await page.getByRole("button", { name: "Focus mode", exact: true }).click();
    await expect(page.locator(".review-focus-card")).toBeVisible();
    await expect(page.locator(".review-kbd-legend")).toBeVisible();
    await expectWcagAA(page);

    // Practice Gradebook: progress bar + objective status filters
    await page.goto("/#/course/physics-em/gradebook");
    await expect(
      page.getByRole("heading", { name: "Practice gradebook", exact: true }),
    ).toBeVisible();
    await expect(page.locator(".gradebook-progress progress")).toBeVisible();
    const filterGroup = page.getByRole("group", {
      name: "Filter objectives by practice status",
    });
    await expect(filterGroup).toBeVisible();
    await expect(
      filterGroup.getByRole("button", { name: /^All objectives \(\d+\)$/ }),
    ).toHaveAttribute("aria-pressed", "true");
    await expect(
      filterGroup.getByRole("button", { name: /^Needs practice \(\d+\)$/ }),
    ).toBeVisible();
    const metFilterBtn = filterGroup.getByRole("button", {
      name: /^Indicator met \(\d+\)$/,
    });
    await expect(metFilterBtn).toBeVisible();
    await metFilterBtn.click();
    await expect(metFilterBtn).toHaveAttribute("aria-pressed", "true");
    await expectWcagAA(page);

    // Case Studio: Markdown copy & download controls
    await page.goto("/#/course/physics-em/cases");
    await expect(
      page.getByRole("heading", { name: "Case studio", exact: true }),
    ).toBeVisible();
    const firstCase = page
      .getByRole("region", { name: "Case response", exact: true })
      .first();
    await expect(
      firstCase.getByRole("button", {
        name: "Copy response (Markdown)",
        exact: true,
      }),
    ).toBeVisible();
    await expect(
      firstCase.getByRole("button", {
        name: "Download draft (.md)",
        exact: true,
      }),
    ).toBeVisible();
    await expectWcagAA(page);
  } finally {
    await deleteGuestSession(page);
  }
});

test("Wave 13 Dark Mode, high-contrast dark, Quick Jump dialog, and qPCR Study Tool preset with zero CSP errors or API writes", async ({
  page,
}) => {
  const writes = monitorApiWrites(page);
  const unexpectedConsoleErrors: string[] = [];
  const pageErrors: string[] = [];
  page.on("console", (msg) => {
    if (msg.type() === "error") {
      const text = msg.text();
      // KaTeX emits inline strut styles and small data:font/woff2 URIs under strict nginx CSP;
      // any script-src CSP violation or application console error must still fail.
      if (
        !/directive ['"]style-src/i.test(text) &&
        !/Loading the font ['"]data:font\//i.test(text)
      ) {
        unexpectedConsoleErrors.push(text);
      }
    }
  });
  page.on("pageerror", (err) => {
    pageErrors.push(String(err));
  });

  await page.goto(
    "/#/tools/qpcr-amplification-efficiency?slope=-3.3219&initialCopies=1000&ct=20&deltaDeltaCt=-2.0",
  );
  await expect(
    page.getByRole("heading", {
      name: "qPCR efficiency & ΔΔCt fold-change",
      exact: true,
    }),
  ).toBeVisible({ timeout: 15_000 });
  await expect(page.locator(".tool-results")).toBeVisible();
  await expect(page.locator('svg[role="img"]').first()).toBeVisible();
  await expect(page.locator(".katex").first()).toBeVisible();

  const darkModeBtn = page.getByRole("button", {
    name: "Dark mode",
    exact: true,
  });
  await darkModeBtn.click();
  await expect(darkModeBtn).toHaveAttribute("aria-pressed", "true");
  await expect(page.locator('meta[name="color-scheme"]')).toHaveAttribute(
    "content",
    "dark",
  );
  await expectWcagAA(page);

  await page.reload();
  await expect(darkModeBtn).toHaveAttribute("aria-pressed", "true");
  await expect(page.locator('meta[name="color-scheme"]')).toHaveAttribute(
    "content",
    "dark",
  );

  // Dark + High contrast WCAG AA check
  const higherContrastBtn = page.getByRole("button", {
    name: "Higher contrast",
    exact: true,
  });
  await higherContrastBtn.click();
  await expect(higherContrastBtn).toHaveAttribute("aria-pressed", "true");
  await expectWcagAA(page);
  await higherContrastBtn.click();
  await expect(higherContrastBtn).toHaveAttribute("aria-pressed", "false");

  // Account Display preferences 3-state selector
  await page.goto("/#/account");
  const themeGroup = page.getByRole("group", { name: "Theme", exact: true });
  await expect(themeGroup).toBeVisible();
  await expect(
    themeGroup.getByRole("radio", { name: "Dark", exact: true }),
  ).toBeChecked();
  await themeGroup.getByRole("radio", { name: "Light", exact: true }).check();
  await expect(darkModeBtn).toHaveAttribute("aria-pressed", "false");
  await themeGroup.getByRole("radio", { name: "Dark", exact: true }).check();
  await expect(darkModeBtn).toHaveAttribute("aria-pressed", "true");

  // Native modal <dialog closedby="any"> Quick jump palette
  await page.getByRole("button", { name: "Quick jump", exact: true }).click();
  const dialog = page.locator("dialog.quick-jump-dialog");
  await expect(dialog).toBeVisible();
  expect(
    await dialog.evaluate(
      (el) => (el as HTMLDialogElement).open && el.matches(":modal"),
    ),
  ).toBe(true);
  await expectWcagAA(page);

  await dialog
    .getByLabel("Jump to course, tool, or bench lab")
    .fill("Cache AMAT");
  await dialog
    .getByRole("option", { name: /Cache AMAT, Amdahl & roofline/ })
    .click();
  await expect(page).toHaveURL(/#\/tools\/cache-amat-amdahl-roofline$/);
  await expect(dialog).toBeHidden();

  // Ctrl+K open and native Esc dismiss
  await page.keyboard.press("Control+k");
  await expect(dialog).toBeVisible();
  await page.keyboard.press("Escape");
  await expect(dialog).toBeHidden();

  expect(pageErrors).toEqual([]);
  expect(unexpectedConsoleErrors).toEqual([]);
  expect(writes).toEqual([]);
});

test("Wave 13 My learning dashboard, Catalog filters/sort, Continue reading CTA, and live symbolic + graph grading", async ({
  page,
}) => {
  try {
    await page.goto("/#/account");
    await page
      .getByRole("button", { name: "Start guest session", exact: true })
      .click();
    await expect(
      page.getByRole("heading", { name: "Guest session", exact: true }),
    ).toBeVisible({ timeout: 15_000 });

    // Enroll in Biophysics (0.3.0) and verify initial resume CTA
    await page.goto("/#/course/biophysics");
    await page
      .getByRole("button", { name: "Enroll in partial course", exact: true })
      .click();
    await expect(page.getByText("Enrolled", { exact: true })).toBeVisible({
      timeout: 20_000,
    });
    const resumeLink = page.locator("a.course-resume-link");
    await expect(resumeLink).toContainText("Start first lesson:");
    await resumeLink.click();
    await expect(page).toHaveURL(
      /#\/course\/biophysics\/lesson\/biophysics-1$/,
    );

    // Mark lesson 1 as read so Course Workspace switches to "Continue reading:"
    await page
      .getByRole("button", { name: "Mark as read", exact: true })
      .click();
    await expect(
      page.getByRole("button", { name: "Marked as read — undo", exact: true }),
    ).toBeVisible();

    // Live interactive symbolic grading (algebraically equivalent form)
    const symbolicCard = page.locator(
      'section[data-question-id="biophysics-1:symbolic-hill-dimer-occupancy"]',
    );
    await expect(symbolicCard).toBeVisible();
    await symbolicCard
      .getByLabel("Algebraic expression")
      .fill("1 / (1 + (Kd / L)^2)");
    await symbolicCard
      .getByRole("button", { name: "Submit practice response", exact: true })
      .click();
    await expect(
      symbolicCard.getByRole("heading", { name: /1 \/ 1 practice points/ }),
    ).toBeVisible({ timeout: 15_000 });

    // Live interactive graph plotting & coordinate grading
    const graphCard = page.locator(
      'section[data-question-id="biophysics-1:graph-michaelis-hill-saturation"]',
    );
    await expect(graphCard).toBeVisible();
    await graphCard.locator('input[name="l_0_x"]').fill("0");
    await graphCard.locator('input[name="l_0_y"]').fill("0");
    await graphCard.locator('input[name="l_2_x"]').fill("2");
    await graphCard.locator('input[name="l_2_y"]').fill("0.5");
    await graphCard.locator('input[name="l_6_x"]').fill("6");
    await graphCard.locator('input[name="l_6_y"]').fill("0.75");
    await expect(graphCard.locator("circle.graph-point-marker")).toHaveCount(3);
    await graphCard
      .getByRole("button", { name: "Submit practice response", exact: true })
      .click();
    await expect(
      graphCard.getByRole("heading", { name: /3 \/ 3 practice points/ }),
    ).toBeVisible({ timeout: 15_000 });
    await expectWcagAA(page);

    // Return to course overview and confirm "Continue reading:" advances to lesson 2
    await page.goto("/#/course/biophysics");
    await expect(page.locator("a.course-resume-link")).toContainText(
      "Continue reading:",
    );

    // Bookmark Nanomedicine without enrolling
    await page.goto("/#/course/nanomedicine");
    await page
      .getByRole("button", { name: "Bookmark course", exact: true })
      .click();
    await expect(
      page.getByRole("button", { name: "Remove bookmark", exact: true }),
    ).toBeVisible();

    // Catalog filters ("Enrolled only", "Bookmarked only") and "Sort by"
    await page.goto("/#/courses");
    const enrolledOnlyBtn = page.getByRole("button", {
      name: "Enrolled only",
      exact: true,
    });
    const bookmarkedOnlyBtn = page.getByRole("button", {
      name: "Bookmarked only",
      exact: true,
    });
    await expect(enrolledOnlyBtn).toBeVisible();
    await expect(bookmarkedOnlyBtn).toBeVisible();
    await enrolledOnlyBtn.click();
    await expect(enrolledOnlyBtn).toHaveAttribute("aria-pressed", "true");
    await expect(page.locator(".course-grid .course-card")).toHaveCount(1);
    await enrolledOnlyBtn.click();

    await bookmarkedOnlyBtn.click();
    await expect(bookmarkedOnlyBtn).toHaveAttribute("aria-pressed", "true");
    await expect(page.locator(".course-grid .course-card")).toHaveCount(1);
    await bookmarkedOnlyBtn.click();

    await page.getByLabel("Sort by").selectOption("lessons");
    await expect(page.getByLabel("Sort by")).toHaveValue("lessons");

    // Upgraded My learning personal study dashboard
    await page.goto("/#/learning");
    await expect(
      page.getByRole("heading", { name: "My learning", exact: true }),
    ).toBeVisible();
    await expect(
      page.getByRole("heading", { name: "Enrolled courses", exact: true }),
    ).toBeVisible();
    await expect(
      page.getByRole("heading", { name: "Bookmarked for later", exact: true }),
    ).toBeVisible();
    await expect(
      page.getByRole("link", { name: "Practice gradebook", exact: true }),
    ).toBeVisible();
    await expect(
      page.getByRole("link", { name: "Review queue", exact: true }),
    ).toBeVisible();
    await expect(
      page.getByRole("link", { name: "Case studio", exact: true }),
    ).toBeVisible();
    await expect(
      page.getByRole("link", {
        name: "Nanomedicine & Targeted Drug Delivery",
        exact: true,
      }),
    ).toBeVisible();
    await expectWcagAA(page);
  } finally {
    await deleteGuestSession(page);
  }
});

test("Wave 14 Quick Jump Degree Track deep-link, Expand/Collapse all, and 33rd Gamma MCA Bench simulator in Light & Dark modes", async ({
  page,
}) => {
  const writes = monitorApiWrites(page);

  await page.goto("/#/courses");
  await expect(
    page.getByRole("heading", {
      name: "Goal-Driven Degree Tracks",
      exact: true,
    }),
  ).toBeVisible({ timeout: 15_000 });

  // Quick Jump search for a Discipline Degree Track deep-links to #/courses?track=...
  await page.getByRole("button", { name: "Quick jump", exact: true }).click();
  const dialog = page.locator("dialog.quick-jump-dialog");
  await expect(dialog).toBeVisible();
  await dialog
    .getByLabel("Jump to course, tool, or bench lab")
    .fill("Nuclear Engineering & Radiation Systems");
  await dialog
    .getByRole("option", { name: /Nuclear Engineering & Radiation Systems/ })
    .first()
    .click();
  await expect(page).toHaveURL(
    /#\/courses\?track=track-nuclear-engineering-radiation-systems$/,
  );
  await expect(dialog).toBeHidden();

  const nuclearCard = page.locator("details.track-card", {
    hasText: "Nuclear Engineering & Radiation Systems",
  });
  await expect(nuclearCard).toHaveAttribute("open", "");
  await expect(nuclearCard.locator(".track-resources")).toContainText(
    /linked study tools/i,
  );
  await expect(nuclearCard.locator(".track-resources")).toContainText(
    /linked bench labs/i,
  );
  await expect(page.locator(".track-filter-status")).toContainText(
    "Nuclear Engineering & Radiation Systems",
  );
  await expectWcagAA(page);

  // Expand all / Collapse all non-exclusive toggle
  const toggleAllBtn = page.getByRole("button", {
    name: /^(Expand all|Collapse all)$/,
  });
  await expect(toggleAllBtn).toHaveAttribute("aria-expanded", "false");
  await toggleAllBtn.click();
  await expect(toggleAllBtn).toHaveAttribute("aria-expanded", "true");
  await toggleAllBtn.click();
  await expect(toggleAllBtn).toHaveAttribute("aria-expanded", "false");

  // 33rd Bench Practice simulator: gamma-spectroscopy-mca-deadtime-triage
  await page.goto(
    "/#/bench/gamma-spectroscopy-mca-deadtime-triage?seed=42&mode=guided",
  );
  await expect(
    page.getByRole("heading", {
      name: "Gamma-ray MCA calibration, dead-time & Currie MDA triage",
      exact: true,
    }),
  ).toBeVisible({ timeout: 15_000 });

  await page.getByRole("button", { name: "Start run", exact: true }).click();
  await expect(page.locator(".bench-schematic svg")).toBeVisible();

  const actionSelect = page.getByRole("combobox", { name: "Action" });
  const doItButton = page.getByRole("button", { name: "Do it", exact: true });
  const logEntries = page.locator(".bench-log > li");

  await actionSelect.selectOption("verify_hv_and_interlock_status");
  await doItButton.click();
  await expect(logEntries).toHaveCount(1);

  await actionSelect.selectOption("acquire_background_spectrum");
  await page
    .getByRole("spinbutton", { name: /Background live time/ })
    .fill("300");
  await doItButton.click();
  await expect(logEntries).toHaveCount(2);

  await actionSelect.selectOption("run_check_source_energy_cal");
  await doItButton.click();
  await expect(logEntries).toHaveCount(3);

  await actionSelect.selectOption("measure_sample_spectrum");
  await page
    .getByRole("spinbutton", { name: /Source-to-detector distance/ })
    .fill("10");
  await page
    .getByRole("combobox", { name: /Amplifier shaping time/ })
    .selectOption("2.0");
  await page
    .getByRole("spinbutton", { name: /Sample preset live time/ })
    .fill("300");
  await doItButton.click();
  await expect(logEntries).toHaveCount(4);

  await actionSelect.selectOption("check_deadtime_and_pileup_ratio");
  await doItButton.click();
  await expect(logEntries).toHaveCount(5);

  await actionSelect.selectOption("compute_currie_mda_and_net_counts");
  await doItButton.click();
  await expect(logEntries).toHaveCount(6);

  // Verify live SVG MCA schematic passes WCAG AA in Dark mode too
  await page.getByRole("button", { name: "Dark mode", exact: true }).click();
  await expectWcagAA(page);

  await actionSelect.selectOption("park_hv_bias_safe");
  await doItButton.click();
  await expect(logEntries).toHaveCount(7);

  await actionSelect.selectOption("submit_mca_triage_diagnosis");
  await doItButton.click();

  await expect(page.locator("#debrief-title")).toBeVisible();
  await expect(
    page.getByRole("button", {
      name: "Copy debrief (Markdown)",
      exact: true,
    }),
  ).toBeVisible();
  await expectWcagAA(page);
  expect(
    writes.filter((req) => !req.includes("/api/v1/bench/protocols/")),
  ).toEqual([]);
});

test("Wave 15: 15-track deep links into Study Tools/Bench Practice, My learning track progress + next ready courses, and optics/microfluidics bench schematics pass WCAG AA", async ({
  page,
}) => {
  try {
    // 1. Track-scoped deep link from Catalog -> Study Tools -> Clear track filter
    await page.goto("/#/courses?track=track-biomedical-engineering");
    const bmeCard = page.locator("details.track-card", {
      hasText: "Biomedical Engineering (BME)",
    });
    await expect(bmeCard).toHaveAttribute("open", "", { timeout: 15_000 });
    await expect(
      bmeCard.getByRole("button", {
        name: "Copy track link for Biomedical Engineering (BME)",
      }),
    ).toBeVisible();
    await bmeCard
      .getByRole("link", {
        name: "Open track study tools for Biomedical Engineering (BME)",
      })
      .click();
    await expect(page).toHaveURL(
      /#\/tools\?track=track-biomedical-engineering$/,
    );
    const toolsTrackBanner = page.locator(".track-filter-banner");
    await expect(toolsTrackBanner).toBeVisible();
    await expect(toolsTrackBanner).toContainText(
      "Biomedical Engineering (BME)",
    );
    await expect(
      page.getByRole("link", {
        name: "Microchannel Hagen–Poiseuille resistance, shear stress & Péclet mixing",
      }),
    ).toBeVisible();
    await page
      .getByRole("link", {
        name: "Microchannel Hagen–Poiseuille resistance, shear stress & Péclet mixing",
      })
      .click();
    await page.getByRole("button", { name: "Calculate", exact: true }).click();
    await expect(page.locator('svg[role="img"]').first()).toBeVisible();
    await expectWcagAA(page);

    // 2. Track-scoped deep link into Bench Practice + both Wave 15 schematics in Dark mode
    await page.goto("/#/bench?track=track-biomedical-engineering");
    const benchTrackBanner = page.locator(".track-filter-banner");
    await expect(benchTrackBanner).toBeVisible({ timeout: 15_000 });
    await expect(benchTrackBanner).toContainText(
      "Biomedical Engineering (BME)",
    );
    await expect(
      page.getByRole("link", {
        name: "Fluorescence microscope Köhler alignment, bleaching & SNR triage",
      }),
    ).toBeVisible();
    await expect(
      page.getByRole("link", {
        name: "Microfluidic flow-focusing chip priming, bubble purge & droplet CV triage",
      }),
    ).toBeVisible();

    await page
      .getByRole("link", {
        name: "Fluorescence microscope Köhler alignment, bleaching & SNR triage",
      })
      .click();
    await page.getByRole("button", { name: "Start run", exact: true }).click();
    await expect(page.locator(".bench-schematic svg")).toBeVisible();
    await page.getByRole("button", { name: "Dark mode", exact: true }).click();
    await expectWcagAA(page);

    await page.goto(
      "/#/bench/microfluidic-droplet-chip-and-bubble-triage?seed=19&mode=guided",
    );
    await page.getByRole("button", { name: "Start run", exact: true }).click();
    await expect(page.locator(".bench-schematic svg")).toBeVisible();
    await expectWcagAA(page);
    // Toggle back to Light mode cleanly
    await page.getByRole("button", { name: "Dark mode", exact: true }).click();

    // 3. Guest enrollment -> My learning Degree Track Progress + next prerequisite-ready courses
    await page.goto("/#/account");
    await page
      .getByRole("button", { name: "Start guest session", exact: true })
      .click();
    await expect(
      page.getByRole("heading", { name: "Guest session", exact: true }),
    ).toBeVisible({ timeout: 15_000 });

    await page.goto("/#/course/calculus-1");
    await page
      .getByRole("button", { name: "Enroll in partial course", exact: true })
      .click();
    await expect(page.getByText("Enrolled", { exact: true })).toBeVisible({
      timeout: 20_000,
    });

    await page.goto("/#/learning");
    await expect(
      page.getByRole("heading", { name: "Degree track progress", exact: true }),
    ).toBeVisible({ timeout: 15_000 });
    const trackCard = page.locator(".learning-track-card").first();
    await expect(trackCard).toBeVisible();
    await expect(trackCard.locator("progress")).toBeVisible();
    await expect(
      trackCard.locator(".learning-next-course-link").first(),
    ).toBeVisible();
    await expectWcagAA(page);
  } finally {
    await deleteGuestSession(page);
  }
});

test("Wave 16: Course Overview track badges & prerequisite readiness, study-plan Markdown export, electrochemistry study tool, and Battery EIS + Cleanroom HEPA schematics pass WCAG AA", async ({
  page,
}) => {
  try {
    // 1. Expand a new Wave 16 discipline track & verify Download study plan (.md) + track Study Tools deep link
    await page.goto(
      "/#/courses?track=track-energy-systems-electrochemistry-thermal",
    );
    const energyCard = page.locator("details.track-card", {
      hasText: "Energy Systems, Electrochemistry & Sustainable Facility Power",
    });
    await expect(energyCard).toHaveAttribute("open", "", { timeout: 15_000 });
    const downloadPlanBtn = energyCard.getByRole("button", {
      name: "Download study plan (.md) for Energy Systems, Electrochemistry & Sustainable Facility Power",
    });
    await expect(downloadPlanBtn).toBeVisible();
    const downloadPromise = page.waitForEvent("download");
    await downloadPlanBtn.click();
    const download = await downloadPromise;
    expect(download.suggestedFilename()).toContain(
      "track-energy-systems-electrochemistry-thermal",
    );
    const downloadedPath = await download.path();
    expect(downloadedPath).toBeTruthy();
    const downloadedMarkdown = readFileSync(downloadedPath!, "utf8");
    expect(downloadedMarkdown).toContain(
      "# Energy Systems, Electrochemistry & Sustainable Facility Power — Self-Study Plan",
    );
    expect(downloadedMarkdown).toContain("## Foundation");
    expect(downloadedMarkdown).toContain("## Core");
    expect(downloadedMarkdown).toContain("## Advanced");
    expect(downloadedMarkdown).toContain(
      "Electrochemical Nernst potential, cell polarization & round-trip efficiency",
    );
    await expectWcagAA(page);

    // 2. Open the new Electrochemistry Study Tool via track-scoped Study Tools link
    await energyCard
      .getByRole("link", {
        name: "Open track study tools for Energy Systems, Electrochemistry & Sustainable Facility Power",
      })
      .click();
    await expect(page).toHaveURL(
      /#\/tools\?track=track-energy-systems-electrochemistry-thermal$/,
    );
    await page
      .getByRole("link", {
        name: "Electrochemical Nernst potential, cell polarization & round-trip efficiency",
      })
      .click();
    await expect(
      page.getByRole("heading", {
        name: "Electrochemical Nernst potential, cell polarization & round-trip efficiency",
        exact: true,
      }),
    ).toBeVisible({ timeout: 15_000 });
    await page.getByRole("button", { name: "Calculate", exact: true }).click();
    await expect(page.locator('svg[role="img"]').first()).toBeVisible();
    await expect(page.locator(".katex").first()).toBeVisible({
      timeout: 15_000,
    });
    await expectWcagAA(page);

    // 3. Verify both Wave 16 Bench Practice simulators + SVG schematics in Light, Dark, and High-Contrast Dark modes
    const darkModeBtn = page.getByRole("button", {
      name: "Dark mode",
      exact: true,
    });
    const higherContrastBtn = page.getByRole("button", {
      name: "Higher contrast",
      exact: true,
    });

    await page.goto(
      "/#/bench/battery-eis-and-capacity-fade-triage?seed=11&mode=guided",
    );
    await expect(
      page.getByRole("heading", {
        name: "Lithium-cell cycling, EIS impedance & thermal-interlock triage",
        exact: true,
      }),
    ).toBeVisible({ timeout: 15_000 });
    await page.getByRole("button", { name: "Start run", exact: true }).click();
    await expect(page.locator(".bench-schematic svg")).toBeVisible();
    await expectWcagAA(page);
    await darkModeBtn.click();
    await expectWcagAA(page);
    await higherContrastBtn.click();
    await expectWcagAA(page);
    await higherContrastBtn.click();
    await darkModeBtn.click();

    await page.goto(
      "/#/bench/cleanroom-hepa-pressure-cascade-triage?seed=23&mode=guided",
    );
    await expect(
      page.getByRole("heading", {
        name: "Cleanroom positive-pressure cascade, HEPA integrity & particle-count triage",
        exact: true,
      }),
    ).toBeVisible({ timeout: 15_000 });
    await page.getByRole("button", { name: "Start run", exact: true }).click();
    await expect(page.locator(".bench-schematic svg")).toBeVisible();
    await expectWcagAA(page);
    await darkModeBtn.click();
    await expectWcagAA(page);
    await higherContrastBtn.click();
    await expectWcagAA(page);
    await higherContrastBtn.click();
    await darkModeBtn.click();

    // 4. Guest session: enroll in a prerequisite, verify Course Overview track badges + prerequisite readiness chips
    await page.goto("/#/account");
    await page
      .getByRole("button", { name: "Start guest session", exact: true })
      .click();
    await expect(
      page.getByRole("heading", { name: "Guest session", exact: true }),
    ).toBeVisible({ timeout: 15_000 });

    await page.goto("/#/course/thermodynamics");
    await page
      .getByRole("button", { name: "Enroll in partial course", exact: true })
      .click();
    await expect(page.getByText("Enrolled", { exact: true })).toBeVisible({
      timeout: 20_000,
    });

    await page.goto("/#/course/electrochemistry-batteries-energy-storage");
    await expect(
      page.getByRole("heading", {
        name: "Degree tracks containing this course",
        exact: true,
      }),
    ).toBeVisible({ timeout: 15_000 });
    await expect(
      page.locator(".course-track-membership-list a", {
        hasText:
          "Energy Systems, Electrochemistry & Sustainable Facility Power",
      }),
    ).toBeVisible();
    await expect(
      page.locator(".course-prereq-status-chip.is-satisfied").first(),
    ).toBeVisible();
    await expect(
      page.locator(".course-prereq-status-chip.is-pending").first(),
    ).toBeVisible();
    await expectWcagAA(page);
  } finally {
    await deleteGuestSession(page);
  }
});

test("Wave 17: Pinned target tracks toggle aria-pressed, persist in localStorage across reload on My learning, export .md, and pass WCAG AA", async ({
  page,
}) => {
  try {
    await page.goto(
      "/#/courses?track=track-semiconductors-photonics-microsystems",
    );
    const semiCard = page.locator("details.track-card", {
      hasText: "Semiconductors, Photonics, Sensors & Microsystems",
    });
    await expect(semiCard).toHaveAttribute("open", "", { timeout: 15_000 });

    const catalogPinBtn = semiCard.getByRole("button", {
      name: "Pin target track for Semiconductors, Photonics, Sensors & Microsystems",
    });
    await expect(catalogPinBtn).toHaveAttribute("aria-pressed", "false");
    await catalogPinBtn.click();
    await expect(catalogPinBtn).toHaveAttribute("aria-pressed", "true");
    await expect(
      page.getByRole("button", { name: "Pinned targets (1)", exact: true }),
    ).toBeVisible();

    const storedPinned = await page.evaluate(() =>
      window.localStorage.getItem("unistem:pref:pinned-tracks"),
    );
    expect(storedPinned).toBe(
      JSON.stringify(["track-semiconductors-photonics-microsystems"]),
    );
    await expectWcagAA(page);

    await page.goto("/#/learning");
    await expect(
      page.getByRole("heading", { name: "Degree track progress", exact: true }),
    ).toBeVisible({ timeout: 15_000 });

    await page.reload();
    await expect(
      page.getByRole("heading", { name: "Degree track progress", exact: true }),
    ).toBeVisible({ timeout: 15_000 });

    const pinnedLearningCard = page.locator(".learning-track-card", {
      hasText: "Semiconductors, Photonics, Sensors & Microsystems",
    });
    await expect(pinnedLearningCard).toBeVisible();
    await expect(
      pinnedLearningCard.locator(".tag-pinned", { hasText: "Pinned target" }),
    ).toBeVisible();
    await expect(
      pinnedLearningCard.getByRole("button", {
        name: "Pin target track for Semiconductors, Photonics, Sensors & Microsystems",
      }),
    ).toHaveAttribute("aria-pressed", "true");
    await expect(
      pinnedLearningCard.locator(".learning-next-course-link").first(),
    ).toBeVisible();

    const downloadPromise = page.waitForEvent("download");
    await pinnedLearningCard
      .getByRole("button", {
        name: "Download study plan (.md) for Semiconductors, Photonics, Sensors & Microsystems",
      })
      .click();
    const download = await downloadPromise;
    expect(download.suggestedFilename()).toContain(
      "track-semiconductors-photonics-microsystems",
    );
    const downloadedPath = await download.path();
    expect(downloadedPath).toBeTruthy();
    const downloadedMarkdown = readFileSync(downloadedPath!, "utf8");
    expect(downloadedMarkdown).toContain(
      "# Semiconductors, Photonics, Sensors & Microsystems — Self-Study Plan",
    );
    expect(downloadedMarkdown).toContain("## Foundation");
    expect(downloadedMarkdown).toContain("## Core");
    expect(downloadedMarkdown).toContain("## Advanced");
    expect(downloadedMarkdown).toContain(
      "MOSFET saturation transfer & Rayleigh lithography resolution",
    );
    await expectWcagAA(page);
  } finally {
    await page
      .evaluate(() => {
        window.localStorage.removeItem("unistem:pref:pinned-tracks");
      })
      .catch(() => {});
  }
});

test("Wave 17: MOSFET Study Tool and Semiconductor + Water RO/UV Bench Practice live /replay schematics pass Light, Dark, and High-Contrast Dark WCAG AA", async ({
  page,
}) => {
  await page.goto("/#/tools/semiconductor-pn-mosfet-lithography");
  await expect(
    page.getByRole("heading", {
      name: "MOSFET saturation transfer & Rayleigh lithography resolution",
      exact: true,
    }),
  ).toBeVisible({ timeout: 15_000 });
  await page.getByRole("button", { name: "Calculate", exact: true }).click();
  await expect(page.locator('svg[role="img"]').first()).toBeVisible();
  await expect(page.locator(".katex").first()).toBeVisible({
    timeout: 15_000,
  });
  await expectWcagAA(page);

  const darkModeBtn = page.getByRole("button", {
    name: "Dark mode",
    exact: true,
  });
  const higherContrastBtn = page.getByRole("button", {
    name: "Higher contrast",
    exact: true,
  });

  await page.goto(
    "/#/bench/semiconductor-mosfet-iv-and-photodiode-triage?seed=13&mode=guided",
  );
  await expect(
    page.getByRole("heading", {
      name: "Semiconductor MOSFET I–V, gate-leakage & photodiode responsivity triage",
      exact: true,
    }),
  ).toBeVisible({ timeout: 15_000 });
  await page.getByRole("button", { name: "Start run", exact: true }).click();
  await expect(page.locator(".bench-schematic svg")).toBeVisible({
    timeout: 15_000,
  });

  const semiActionSelect = page.getByRole("combobox", { name: "Action" });
  const semiDoItBtn = page.getByRole("button", { name: "Do it", exact: true });
  const semiLogEntries = page.locator(".bench-log > li");
  await semiActionSelect.selectOption("verify_esd_and_smu_compliance");
  await semiDoItBtn.click();
  await expect(semiLogEntries).toHaveCount(1);
  await semiActionSelect.selectOption("sweep_mosfet_transfer");
  await page
    .getByRole("spinbutton", { name: "Drain bias voltage V_DS (V)" })
    .fill("2.5");
  await semiDoItBtn.click();
  await expect(semiLogEntries).toHaveCount(2);

  await expectWcagAA(page);
  await darkModeBtn.click();
  await expectWcagAA(page);
  await higherContrastBtn.click();
  await expectWcagAA(page);
  await higherContrastBtn.click();
  await darkModeBtn.click();

  await page.goto(
    "/#/bench/water-ro-membrane-fouling-and-uv-triage?seed=17&mode=guided",
  );
  await expect(
    page.getByRole("heading", {
      name: "Reverse-osmosis membrane fouling, salt-rejection & UV-C fluence triage",
      exact: true,
    }),
  ).toBeVisible({ timeout: 15_000 });
  await page.getByRole("button", { name: "Start run", exact: true }).click();
  await expect(page.locator(".bench-schematic svg")).toBeVisible({
    timeout: 15_000,
  });

  const waterActionSelect = page.getByRole("combobox", { name: "Action" });
  const waterDoItBtn = page.getByRole("button", {
    name: "Do it",
    exact: true,
  });
  const waterLogEntries = page.locator(".bench-log > li");
  await waterActionSelect.selectOption(
    "verify_isolation_and_non_potable_scope",
  );
  await waterDoItBtn.click();
  await expect(waterLogEntries).toHaveCount(1);
  await waterActionSelect.selectOption("scan_ro_feed_and_dp");
  await waterDoItBtn.click();
  await expect(waterLogEntries).toHaveCount(2);

  await expectWcagAA(page);
  await darkModeBtn.click();
  await expectWcagAA(page);
  await higherContrastBtn.click();
  await expectWcagAA(page);
  await higherContrastBtn.click();
  await darkModeBtn.click();
});

test("Wave 17: Guest session Course Overview 'Unlocks next' renders specific prerequisite readiness chips and passes WCAG AA", async ({
  page,
}) => {
  try {
    await page.goto("/#/account");
    await page
      .getByRole("button", { name: "Start guest session", exact: true })
      .click();
    await expect(
      page.getByRole("heading", { name: "Guest session", exact: true }),
    ).toBeVisible({ timeout: 15_000 });

    await page.goto("/#/course/physics-em");
    const unlocksSection = page
      .getByRole("heading", { name: "Unlocks next", exact: true })
      .locator("..");
    await expect(unlocksSection).toBeVisible({ timeout: 15_000 });

    const circuitsItem = unlocksSection
      .locator(".course-unlocks-item", {
        hasText: "Electrical Circuits I",
      })
      .first();
    await expect(
      circuitsItem.locator(".course-prereq-status-chip"),
    ).toContainText("Enroll in this course first");

    const opticsItem = unlocksSection.locator(".course-unlocks-item", {
      hasText: "Optics, Photonics & Scientific Microscopy",
    });
    await expect(
      opticsItem.locator(".course-prereq-status-chip"),
    ).toContainText("2 more prerequisites needed");

    await page
      .getByRole("button", { name: "Enroll in partial course", exact: true })
      .click();
    await expect(page.getByText("Enrolled", { exact: true })).toBeVisible({
      timeout: 20_000,
    });

    await expect(
      circuitsItem.locator(".course-prereq-status-chip"),
    ).toContainText("Ready to enroll");
    await expect(
      opticsItem.locator(".course-prereq-status-chip"),
    ).toContainText("1 more prerequisite needed");

    const semiItem = unlocksSection.locator(".course-unlocks-item", {
      hasText:
        "Semiconductor Devices, Photodetectors, MEMS & Cleanroom Microfabrication",
    });
    await expect(semiItem.locator(".course-prereq-status-chip")).toContainText(
      "2 more prerequisites needed",
    );

    const recommendedDetails = unlocksSection.locator(
      "details.course-unlocks-recommended",
    );
    await recommendedDetails.locator("summary").click();
    const physChemItem = recommendedDetails.locator(".course-unlocks-item", {
      hasText: "Physical Chemistry",
    });
    await expect(
      physChemItem.locator(".course-prereq-status-chip"),
    ).toContainText("2 more prerequisites needed");

    await expectWcagAA(page);
  } finally {
    await deleteGuestSession(page);
  }
});

test("Wave 18: My learning reading progress & due badges, LessonStudy paired strip, course-scoped tools + CSV export, and QuickJump keyboard navigation", async ({
  page,
}) => {
  try {
    await page.goto("/#/account");
    await page
      .getByRole("button", { name: "Start guest session", exact: true })
      .click();
    await expect(
      page.getByRole("heading", { name: "Guest session", exact: true }),
    ).toBeVisible({ timeout: 15_000 });

    // Enroll in Wave 18 Biomedical Imaging course and mark lesson 1 read
    await page.goto("/#/course/biomedical-imaging-medical-physics-diagnostics");
    await page
      .getByRole("button", { name: "Enroll in partial course", exact: true })
      .click();
    await expect(page.getByText("Enrolled", { exact: true })).toBeVisible({
      timeout: 20_000,
    });
    await page.locator("a.course-resume-link").click();
    await page
      .getByRole("button", { name: "Mark as read", exact: true })
      .click();
    await expect(
      page.getByRole("button", { name: "Marked as read — undo", exact: true }),
    ).toBeVisible();

    // Verify LessonStudy paired-simulator strip links to course-scoped Study Tools
    const pairedToolsLink = page.locator(
      'a[href="#/tools?course=biomedical-imaging-medical-physics-diagnostics"]',
    );
    await expect(pairedToolsLink.first()).toBeVisible();
    await pairedToolsLink.first().click();
    await expect(page).toHaveURL(
      /#\/tools\?course=biomedical-imaging-medical-physics-diagnostics$/,
    );
    await expect(
      page.getByRole("heading", {
        name: "Biomedical imaging: CT Hounsfield, MRI Ernst angle & ultrasound reflection",
        exact: true,
      }),
    ).toBeVisible({ timeout: 15_000 });
    await page.getByRole("button", { name: "Calculate", exact: true }).click();
    await expect(page.locator('svg[role="img"]').first()).toBeVisible();

    // Client-side curve CSV download
    const csvDownloadPromise = page.waitForEvent("download");
    await page
      .getByRole("button", { name: "Download curve (.csv)", exact: true })
      .click();
    const csvDownload = await csvDownloadPromise;
    expect(csvDownload.suggestedFilename()).toBe(
      "imaging-ct-mri-ultrasound-snr-curve.csv",
    );
    const csvPath = await csvDownload.path();
    expect(csvPath).toBeTruthy();
    expect(readFileSync(csvPath!, "utf8")).toContain("Flip angle");
    await expectWcagAA(page);

    // QuickJumpDialog ArrowDown + Enter keyboard navigation to the 2nd option (Daily review)
    await page.keyboard.press("Control+k");
    const dialog = page.locator("dialog.quick-jump-dialog");
    await expect(dialog).toBeVisible();
    const combo = dialog.getByRole("combobox", {
      name: "Jump to course, tool, or bench lab",
    });
    const quickJumpOptions = dialog.getByRole("option");
    const firstOption = quickJumpOptions.nth(0);
    const secondOption = quickJumpOptions.nth(1);
    await expect(firstOption).toHaveAttribute("aria-selected", "true");
    const secondOptionId = await secondOption.getAttribute("id");
    expect(secondOptionId).toBeTruthy();
    await combo.press("ArrowDown");
    await expect(secondOption).toHaveAttribute("aria-selected", "true");
    await expect(firstOption).toHaveAttribute("aria-selected", "false");
    await expect(combo).toHaveAttribute(
      "aria-activedescendant",
      secondOptionId!,
    );
    await combo.press("Enter");
    await expect(dialog).toBeHidden();
    await expect(page).toHaveURL(/#\/review$/);

    // Navigate to My learning and verify GET /api/v1/learning/summary reading progress bar & card badge
    await page.getByRole("link", { name: /My learning/ }).click();
    await expect(page).toHaveURL(/#\/learning$/);

    const courseCard = page.locator(".learning-course-card", {
      hasText: "Biomedical Imaging Physics",
    });
    await expect(courseCard).toBeVisible({ timeout: 15_000 });
    await expect(
      courseCard.getByText("1 / 17 lessons marked read"),
    ).toBeVisible();
    await expect(courseCard.locator("progress")).toHaveAttribute("value", "1");
    await expect(courseCard.locator("progress")).toHaveAttribute("max", "17");
    const cardBadge = courseCard.locator("span.learning-due-badge");
    await expect(cardBadge).toHaveClass(/is-new/);
    await expect(cardBadge).toHaveText("80 new cards");
    await expect(
      courseCard.getByRole("link", { name: "Review queue", exact: true }),
    ).toHaveAttribute(
      "href",
      "#/course/biomedical-imaging-medical-physics-diagnostics/review",
    );
    await expectWcagAA(page);
  } finally {
    await deleteGuestSession(page);
  }
});

test("Wave 18: Buck Converter & Biomedical Imaging Phantom Bench Practice live /replay schematics + Related courses pass Light, Dark, and High-Contrast Dark WCAG AA", async ({
  page,
}) => {
  const darkModeBtn = page.getByRole("button", {
    name: "Dark mode",
    exact: true,
  });
  const higherContrastBtn = page.getByRole("button", {
    name: "Higher contrast",
    exact: true,
  });

  // Bench #40: Synchronous buck converter gate-drive, inductor-saturation & thermal triage
  await page.goto(
    "/#/bench/power-converter-buck-thermal-and-gate-drive-triage?seed=19&mode=guided",
  );
  await expect(
    page.getByRole("heading", {
      name: "Synchronous buck converter gate-drive, inductor-saturation & thermal triage",
      exact: true,
    }),
  ).toBeVisible({ timeout: 15_000 });
  await expect(
    page.getByRole("link", {
      name: /Power Electronics, Magnetics, Switched-Mode Converters & Motor Drives/,
    }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Start run", exact: true }).click();
  await expect(page.locator(".bench-schematic svg")).toBeVisible({
    timeout: 15_000,
  });

  const buckActionSelect = page.getByRole("combobox", { name: "Action" });
  const buckDoItBtn = page.getByRole("button", { name: "Do it", exact: true });
  const buckLogEntries = page.locator(".bench-log > li");
  await buckActionSelect.selectOption("verify_isolation_and_current_limit");
  await buckDoItBtn.click();
  await expect(buckLogEntries).toHaveCount(1);
  await buckActionSelect.selectOption(
    "check_zero_power_continuity_and_bus_discharge",
  );
  await buckDoItBtn.click();
  await expect(buckLogEntries).toHaveCount(2);
  await buckActionSelect.selectOption("capture_gate_drive_deadtime");
  await page
    .getByRole("spinbutton", { name: "PWM switching frequency (kHz)" })
    .fill("100");
  await buckDoItBtn.click();
  await expect(buckLogEntries).toHaveCount(3);

  await expectWcagAA(page);
  await darkModeBtn.click();
  await expectWcagAA(page);
  await higherContrastBtn.click();
  await expectWcagAA(page);
  await higherContrastBtn.click();
  await darkModeBtn.click();

  // Bench #41: Biomedical imaging phantom CT HU, MRI B0/RF SNR & ultrasound coupling triage
  await page.goto(
    "/#/bench/biomedical-imaging-phantom-ct-mri-snr-triage?seed=23&mode=guided",
  );
  await expect(
    page.getByRole("heading", {
      name: "Biomedical imaging phantom CT HU, MRI B₀/RF SNR & ultrasound coupling triage",
      exact: true,
    }),
  ).toBeVisible({ timeout: 15_000 });
  await expect(
    page.getByRole("link", {
      name: /Biomedical Imaging Physics, Tomographic Reconstruction & Quantitative Diagnostics/,
    }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Start run", exact: true }).click();
  await expect(page.locator(".bench-schematic svg")).toBeVisible({
    timeout: 15_000,
  });

  const imgActionSelect = page.getByRole("combobox", { name: "Action" });
  const imgDoItBtn = page.getByRole("button", { name: "Do it", exact: true });
  const imgLogEntries = page.locator(".bench-log > li");
  await imgActionSelect.selectOption("verify_phantom_scope_and_interlocks");
  await imgDoItBtn.click();
  await expect(imgLogEntries).toHaveCount(1);
  await imgActionSelect.selectOption("inspect_phantom_alignment_and_temp");
  await imgDoItBtn.click();
  await expect(imgLogEntries).toHaveCount(2);
  await imgActionSelect.selectOption("acquire_ct_hu_linearity_scan");
  await page
    .getByRole("spinbutton", { name: "CT X-ray tube voltage (kV)" })
    .fill("100");
  await imgDoItBtn.click();
  await expect(imgLogEntries).toHaveCount(3);

  await expectWcagAA(page);
  await darkModeBtn.click();
  await expectWcagAA(page);
  await higherContrastBtn.click();
  await expectWcagAA(page);
  await higherContrastBtn.click();
  await darkModeBtn.click();
});

test("Wave 19: Daily Review Hub Focus Mode shortcuts, enriched My learning cards, and Cryobiology symbolic variable chips pass WCAG AA", async ({
  page,
}) => {
  try {
    await page.goto("/#/account");
    await page
      .getByRole("button", { name: "Start guest session", exact: true })
      .click();
    await expect(
      page.getByRole("heading", { name: "Guest session", exact: true }),
    ).toBeVisible({ timeout: 15_000 });

    // 1. Enroll in Wave 19 Cryobiology course and exercise symbolic variable chips + live grading
    await page.goto(
      "/#/course/cryobiology-biopreservation-low-temperature-biophysics",
    );
    await page
      .getByRole("button", { name: "Enroll in partial course", exact: true })
      .click();
    await expect(page.getByText("Enrolled", { exact: true })).toBeVisible({
      timeout: 20_000,
    });

    await page.goto(
      "/#/course/cryobiology-biopreservation-low-temperature-biophysics/lesson/cryobiology-biopreservation-low-temperature-biophysics-2",
    );
    const symbolicCard = page.locator(
      'section[data-question-id="cryobiology-biopreservation-low-temperature-biophysics-2:symbolic-boyle-vant-hoff"]',
    );
    await expect(symbolicCard).toBeVisible({ timeout: 15_000 });
    const chipGroup = symbolicCard.getByRole("group", {
      name: "Insert declared variables",
    });
    await expect(chipGroup).toBeVisible();
    await chipGroup.getByRole("button", { name: "V_b", exact: true }).click();
    const symbolicInput = symbolicCard.getByLabel("Algebraic expression");
    await expect(symbolicInput).toHaveValue("V_b");
    await expect(symbolicInput).toBeFocused();
    await symbolicInput.fill("V_b + (1 - V_b) * C_0 / C_e");
    await symbolicCard
      .getByRole("button", { name: "Submit practice response", exact: true })
      .click();
    await expect(
      symbolicCard.getByRole("heading", { name: /2 \/ 2 practice points/ }),
    ).toBeVisible({ timeout: 15_000 });
    await expectWcagAA(page);

    // 2. Navigate to My learning and verify enriched practice count, Continue reading link, and daily review CTA
    await page.getByRole("link", { name: /My learning/ }).click();
    await expect(page).toHaveURL(/#\/learning$/);

    const reviewCta = page.locator("a.learning-review-cta-link");
    await expect(reviewCta).toBeVisible({ timeout: 15_000 });
    await expect(reviewCta).toHaveAttribute("href", "#/review");

    const cryoCard = page.locator(".learning-course-card", {
      hasText: "Cryobiology, Biopreservation",
    });
    await expect(cryoCard).toBeVisible();
    await expect(
      cryoCard.getByText(/1 \/ \d+ practice items attempted/),
    ).toBeVisible();
    const continueLink = cryoCard.locator("a.learning-continue-link");
    await expect(continueLink).toBeVisible();
    await expect(continueLink).toContainText("Continue reading:");
    await expect(continueLink).toHaveAttribute(
      "href",
      "#/course/cryobiology-biopreservation-low-temperature-biophysics/lesson/cryobiology-biopreservation-low-temperature-biophysics-1",
    );
    await expectWcagAA(page);

    // 3. Open Daily Review Hub (#/review), verify Focus Mode Space reveal, rating shortcut, and live progress update
    await reviewCta.click();
    await expect(page).toHaveURL(/#\/review$/);
    await expect(
      page.getByRole("heading", { name: "Daily review", level: 1 }),
    ).toBeVisible({ timeout: 15_000 });

    const focusCard = page.locator(".review-focus-card");
    await expect(focusCard).toBeVisible({ timeout: 15_000 });
    const progressBar = page.locator(".review-queue-progress progress");
    await expect(progressBar).toHaveAttribute("value", "0");

    // Focus main container so Space and rating shortcut fire outside any button/input
    await page.locator("#main-content").focus();
    await page.keyboard.press("Space");
    await expect(focusCard.locator(".review-focus-answer")).toBeVisible();

    await page.keyboard.press("3");
    await expect(page.locator(".review-hub-status")).toContainText(
      /Saved “good”/,
      { timeout: 15_000 },
    );
    await expect(progressBar).toHaveAttribute("value", "1");
    await expectWcagAA(page);
  } finally {
    await deleteGuestSession(page);
  }
});

test("Wave 19: Catalytic Packed-Bed, Mass Spec ESI & Robotics Kalman/IMU Bench Practice live /replay SVG schematics pass Light, Dark, and High-Contrast Dark WCAG AA", async ({
  page,
}) => {
  const darkModeBtn = page.getByRole("button", {
    name: "Dark mode",
    exact: true,
  });
  const higherContrastBtn = page.getByRole("button", {
    name: "Higher contrast",
    exact: true,
  });

  const wave19BenchProtocols = [
    {
      id: "catalytic-packed-bed-rtd-and-selectivity-triage",
      seed: 19,
    },
    {
      id: "mass-spec-esi-tuning-and-mass-calibration-triage",
      seed: 23,
    },
    {
      id: "robotics-kalman-imu-and-compliance-triage",
      seed: 29,
    },
  ];

  for (const protocol of wave19BenchProtocols) {
    await page.goto(
      `/#/bench/${encodeURIComponent(protocol.id)}?seed=${protocol.seed}&mode=guided`,
    );
    const startRunBtn = page.getByRole("button", {
      name: "Start run",
      exact: true,
    });
    await expect(startRunBtn).toBeVisible({ timeout: 15_000 });
    await expect(
      page.getByRole("heading", { name: "Related courses" }),
    ).toBeVisible();

    await startRunBtn.click();
    await expect(page.locator(".bench-schematic svg")).toBeVisible({
      timeout: 15_000,
    });

    if ((await page.locator(".bench-action input").count()) === 0) {
      await page.getByRole("button", { name: "Do it", exact: true }).click();
      await expect(page.locator(".bench-log > li")).toHaveCount(1, {
        timeout: 15_000,
      });
    }

    await expectWcagAA(page);
    await darkModeBtn.click();
    await expectWcagAA(page);
    await higherContrastBtn.click();
    await expectWcagAA(page);
    await higherContrastBtn.click();
    await darkModeBtn.click();
  }
});

test("Wave 20: Study Tool baseline curve comparison, multi-tier Course Overview prerequisite path disclosure, and My learning objective indicators pass WCAG AA", async ({
  page,
}) => {
  try {
    // 1. Study Tool baseline curve pinning, comparison table, and Clear baseline flow
    await page.goto(
      "/#/tools/wlc-polymer-force?temperature=310&persistenceLength=50&contourLength=1000&extension=750",
    );
    await expect(
      page.getByRole("heading", {
        name: "Worm-like chain (WLC) force",
        exact: true,
      }),
    ).toBeVisible({ timeout: 15_000 });
    await expect(page.locator(".study-tool-svg")).toBeVisible();

    await page
      .getByRole("button", { name: "Pin baseline", exact: true })
      .click();
    await expect(page.locator(".baseline-pinned-note")).toContainText(
      /Baseline pinned/,
    );
    await expect(
      page.getByRole("button", { name: "Clear baseline", exact: true }),
    ).toBeVisible();

    const persistenceInput = page.getByRole("spinbutton", {
      name: "Persistence length Lp (nm)",
    });
    await persistenceInput.fill("25");
    await page.getByRole("button", { name: "Calculate", exact: true }).click();

    const compareTable = page.locator(".baseline-compare-table");
    await expect(compareTable).toBeVisible();
    await expect(
      compareTable.getByRole("columnheader", { name: "Pinned baseline" }),
    ).toBeVisible();
    await expect(
      compareTable.getByRole("columnheader", { name: "Current" }),
    ).toBeVisible();
    await expect(page.locator(".chart-legend")).toContainText(
      /Pinned baseline/,
    );
    await expectWcagAA(page);

    await page
      .getByRole("button", { name: "Clear baseline", exact: true })
      .click();
    await expect(compareTable).toBeHidden();
    await expect(
      page.getByRole("button", { name: "Pin baseline", exact: true }),
    ).toBeVisible();

    // 2. Start guest session, open multi-tier Course Overview prerequisite path disclosure, and verify forward step labels
    await page.goto("/#/account");
    await page
      .getByRole("button", { name: "Start guest session", exact: true })
      .click();
    await expect(
      page.getByRole("heading", { name: "Guest session", exact: true }),
    ).toBeVisible({ timeout: 15_000 });

    await page.goto("/#/course/quantitative-neuroscience-neural-engineering");
    await expect(
      page
        .getByRole("heading", {
          name: /Quantitative Neuroscience/,
          level: 1,
        })
        .first(),
    ).toBeVisible({ timeout: 15_000 });

    const prereqChain = page.locator("details.prereq-chain");
    await expect(prereqChain).toBeVisible();
    await prereqChain.locator("summary").click();
    await expect(prereqChain).toHaveJSProperty("open", true);
    await expect(prereqChain).toContainText(
      /Step 1 of \d+ — Earliest foundations/,
    );
    await expect(prereqChain).toContainText(
      /Step \d+ of \d+ — Immediate prerequisites/,
    );
    await expect(prereqChain).toContainText("Not yet enrolled");

    await page
      .getByRole("button", { name: "Enroll in partial course", exact: true })
      .click();
    await expect(page.getByText("Enrolled", { exact: true })).toBeVisible({
      timeout: 20_000,
    });
    await expectWcagAA(page);

    // 3. Verify My learning renders objective practice indicators wording from live /api/v1/learning/summary
    await page.getByRole("link", { name: /My learning/ }).click();
    await expect(page).toHaveURL(/#\/learning$/);
    const neuroCard = page.locator(".learning-course-card", {
      hasText: "Quantitative Neuroscience",
    });
    await expect(neuroCard).toBeVisible({ timeout: 15_000 });
    await expect(
      neuroCard.getByText(
        /\d+ \/ \d+ objective practice indicators met \(provisional\)/,
      ),
    ).toBeVisible({ timeout: 15_000 });
    await expectWcagAA(page);
  } finally {
    await deleteGuestSession(page);
  }
});

test("Wave 20: Cryopreservation Vitrification, UHV Pumpdown/RGA & RF VNA S11/EMI Bench Practice live /replay SVG schematics pass Light, Dark, and High-Contrast Dark WCAG AA", async ({
  page,
}) => {
  const darkModeBtn = page.getByRole("button", {
    name: "Dark mode",
    exact: true,
  });
  const higherContrastBtn = page.getByRole("button", {
    name: "Higher contrast",
    exact: true,
  });

  const wave20BenchProtocols = [
    {
      id: "cryopreservation-vitrification-and-warming-triage",
      seed: 21,
    },
    {
      id: "uhv-pumpdown-rga-leak-and-cryostat-triage",
      seed: 24,
    },
    {
      id: "rf-vna-s11-matching-and-emi-triage",
      seed: 27,
    },
  ];

  for (const protocol of wave20BenchProtocols) {
    await page.goto(
      `/#/bench/${encodeURIComponent(protocol.id)}?seed=${protocol.seed}&mode=guided`,
    );
    const startRunBtn = page.getByRole("button", {
      name: "Start run",
      exact: true,
    });
    await expect(startRunBtn).toBeVisible({ timeout: 15_000 });
    await expect(
      page.getByRole("heading", { name: "Related courses" }),
    ).toBeVisible();

    await startRunBtn.click();
    const schematicSvg = page.locator(".bench-schematic svg");
    await expect(schematicSvg).toBeVisible({ timeout: 15_000 });
    await expect(schematicSvg).toHaveAttribute("role", "img");
    const svgBox = await schematicSvg.boundingBox();
    expect(svgBox?.width ?? 0).toBeGreaterThan(100);
    expect(svgBox?.height ?? 0).toBeGreaterThan(60);
    await expect(schematicSvg.locator("text").first()).toBeVisible();

    if ((await page.locator(".bench-action input").count()) === 0) {
      await page.getByRole("button", { name: "Do it", exact: true }).click();
      await expect(page.locator(".bench-log > li")).toHaveCount(1, {
        timeout: 15_000,
      });
    }

    await expectWcagAA(page);
    await darkModeBtn.click();
    await expectWcagAA(page);
    await higherContrastBtn.click();
    await expectWcagAA(page);
    await higherContrastBtn.click();
    await darkModeBtn.click();
  }
});
