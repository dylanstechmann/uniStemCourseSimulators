import AxeBuilder from "@axe-core/playwright";
import { expect, test, type Page } from "@playwright/test";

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
