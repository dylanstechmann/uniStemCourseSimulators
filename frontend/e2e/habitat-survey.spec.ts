import AxeBuilder from "@axe-core/playwright";
import { expect, test, type Page } from "@playwright/test";
import { readFile } from "node:fs/promises";

const courseId = "agriculture-construction-habitats";
const courseTitle =
  "Agriculture, Construction and Closed-Loop Habitats (partial interdisciplinary survey)";
const pathwayTitle = "Agriculture, Construction and Habitat Systems";

const lessons = [
  {
    id: `${courseId}-1`,
    title: "Agricultural systems, inventories and site boundaries",
    evidence: "closing stock = opening stock + inputs − outputs",
  },
  {
    id: `${courseId}-2`,
    title: "PPFD, DLI, photoperiod, timers and lighting energy",
    evidence: "DLI = PPFD × hours × 3600 / 1,000,000.",
  },
  {
    id: `${courseId}-3`,
    title: "Water and nutrient inventories, climate sensors and control",
    evidence: "no nutrient formulation",
  },
  {
    id: `${courseId}-4`,
    title: "Plant base-editing evidence: controls, comparators and limitations",
    evidence: "2025 correction",
  },
  {
    id: `${courseId}-23`,
    title:
      "Crop lineage-by-environment evidence: from molecular and phenotypic observations to bounded yield and resource-use claims",
    evidence: "claim ladder",
    resources: ["labs/crop-lineage-environment.csv"],
  },
  {
    id: `${courseId}-5`,
    title:
      "Conceptual load paths, work breakdown and construction dependencies",
    evidence: "A sketch does not demonstrate capacity.",
  },
  {
    id: `${courseId}-6`,
    title: "Closed-loop habitat energy, water and outage balances",
    evidence: "not a life-support design",
  },
  {
    id: `${courseId}-7`,
    title: "Synthetic-data habitat audit lab",
    evidence: "habitat-audit.csv",
    resources: ["labs/habitat-audit.csv", "labs/site-comparison.csv"],
  },
  {
    id: `${courseId}-9`,
    title: "Habitat outage-budget lab",
    evidence: "unserved energy (kWh) = demand − delivered energy",
    resources: ["labs/habitat-outage-budget.csv"],
  },
  {
    id: `${courseId}-project-guide`,
    title:
      "Optional integrative project guide: bounded habitat evidence package",
    evidence: "five linked milestone records",
    resources: [
      "labs/habitat-audit.csv",
      "assignments/habitat-project-rehearsal.csv",
    ],
  },
  {
    id: `${courseId}-10`,
    title: "Closed-loop sustainability and resource reserves",
    evidence: "A passing ledger is not sustainability evidence",
  },
  {
    id: `${courseId}-11`,
    title:
      "Sustainability replay lab: coupled reserves under a shared energy budget",
    evidence: "nine rows are linked by carried reserves",
    resources: ["labs/sustainability-replay.csv"],
  },
  {
    id: `${courseId}-12`,
    title: "Recurring operating energy versus one-time construction energy",
    evidence:
      "campaign total = construction energy + operating days × daily operating load",
  },
  {
    id: `${courseId}-13`,
    title:
      "Cross-ledger reconciliation lab: separate clocks, coverage gaps and evidence versus readiness",
    evidence: "787.515 kWh of unserved shared-bus energy over six days",
    resources: ["labs/cross-ledger-reconciliation.csv"],
  },
  {
    id: `${courseId}-14`,
    title: "Farm dispatch and recovery accounting",
    evidence: "never counted twice",
    resources: ["labs/farm-dispatch-recovery.csv"],
  },
  {
    id: `${courseId}-15`,
    title: "Construction gates and staged build evidence",
    evidence: "UNRESOLVED",
    resources: ["labs/construction-gate-sequence.csv"],
  },
  {
    id: `${courseId}-16`,
    title: "Settlement resource balance and cross-zone dependencies",
    evidence: "food_kcal_per_day",
    resources: ["labs/settlement-001-balance.csv"],
  },
  {
    id: `${courseId}-17`,
    title:
      "Multi-site settlement bottlenecks: Earth, Moon, Mars, underwater, and orbital tradeoffs",
    evidence: "-0.030005",
    resources: [
      "labs/settlement-002-site-summary.csv",
      "labs/settlement-002-multisite-balance.csv",
    ],
  },
  {
    id: `${courseId}-18`,
    title:
      "Who does the work? Allocating tasks across crew, humanoids, drones and construction equipment",
    evidence: "exceeds_settlement_002_surplus",
    resources: [
      "labs/settlement-003-site-summary.csv",
      "labs/settlement-003-humanoid-gaps.csv",
      "labs/settlement-003-task-assignments.csv",
    ],
  },
  {
    id: `${courseId}-19`,
    title:
      "Deep-space closed-loop transit ledgers & humanoid fleet-relief tradeoffs",
    evidence: "physical_flight_ready",
    resources: [
      "labs/settlement-004-deep-space-ledgers.csv",
      "labs/settlement-004-site-summary.csv",
      "labs/settlement-004-counterfactual-cap-inc.csv",
    ],
  },
  {
    id: `${courseId}-20`,
    title:
      "Portfolio consolidation (20 → 14 repos), targeted 3-site fleet relief, unified workshop spares & compound microgrid stress",
    evidence: "within_active_14_repo_adjusted_surplus",
    resources: [
      "labs/settlement-005-site-summary.csv",
      "labs/settlement-005-counterfactual-cap-inc.csv",
      "labs/settlement-005-energy-thermal-overlay.csv",
    ],
  },
  {
    id: `${courseId}-21`,
    title:
      "Radiator area, O₂ closure, 6-habitat electrical bus closure & Florida storm-resilience sizing",
    evidence: "prefer_non_humanoid_stationary_first",
    resources: [
      "labs/settlement-006-site-summary.csv",
      "labs/settlement-006-closure-trade-summary.csv",
      "labs/settlement-006-energy-thermal-overlay.csv",
      "labs/settlement-006-counterfactual-cap-inc.csv",
    ],
  },
  {
    id: `${courseId}-22`,
    title:
      "Post-Sabatier >50% O₂ closure (PPA/Bosch r_O2 = 1/(2 − α)) & transient multi-day Lunar/Mars/Florida outage storage",
    evidence: "19.195581%",
    resources: [
      "labs/settlement-007-site-summary.csv",
      "labs/settlement-007-closure-trade-summary.csv",
      "labs/settlement-007-energy-thermal-overlay.csv",
    ],
  },
];

function monitorApiWrites(page: Page) {
  const writes: string[] = [];
  page.on("request", (request) => {
    if (
      request.url().includes("/api/") &&
      !["GET", "HEAD", "OPTIONS"].includes(request.method())
    )
      writes.push(request.url());
  });
  return writes;
}

async function expectBasicAccessibility(page: Page) {
  const accessibility = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"])
    .analyze();
  expect(accessibility.violations).toEqual([]);
}

test("catalog, pathway, all lesson routes, synthetic CSVs and cases are public", async ({
  page,
}) => {
  const writes = monitorApiWrites(page);
  await page.goto("/");
  const search = page.getByRole("searchbox", { name: "Search courses" });
  await search.fill("Closed-Loop");
  const catalogLink = page.getByRole("link", {
    name: courseTitle,
    exact: true,
  });
  await expect(catalogLink).toBeVisible();
  await catalogLink.click();
  await expect(
    page.locator(".section-heading").getByRole("heading", {
      name: courseTitle,
      exact: true,
    }),
  ).toBeVisible();
  await expect(
    page.getByText("23 available lessons", { exact: true }),
  ).toBeVisible();

  await page.goto("/");
  const pathway = page
    .locator("details.pathway-card")
    .filter({ has: page.getByText(pathwayTitle, { exact: true }) });
  await expect(pathway).toHaveCount(1);
  const pathwaySummary = pathway.locator("summary");
  await pathwaySummary.focus();
  await page.keyboard.press("Enter");
  await expect(pathway).toHaveAttribute("open", "");
  const pathwayLink = pathway.getByRole("link", {
    name: `Open available partial package: ${courseTitle}`,
    exact: true,
  });
  await expect(pathwayLink).toHaveAttribute("href", `#/course/${courseId}`);
  await expectBasicAccessibility(page);
  await pathwayLink.click();

  const lessonNavigation = page.getByRole("navigation", {
    name: "Lessons",
    exact: true,
  });
  for (const [index, lesson] of lessons.entries()) {
    await lessonNavigation
      .getByRole("link", { name: lesson.title, exact: true })
      .click();
    await expect(page).toHaveURL(
      new RegExp(`#\\/course\\/${courseId}\\/lesson\\/${lesson.id}$`),
    );
    const article = page.locator("article.lesson-reader");
    await expect(
      article.getByRole("heading", {
        name: lesson.title,
        exact: true,
        level: 2,
      }),
    ).toBeVisible();
    await expect(article).toContainText(lesson.evidence);
    await expect(page.locator("[data-question-id]")).toHaveCount(6);
    const retrieval = page.getByRole("region", {
      name: "Retrieval practice",
      exact: true,
    });
    await expect(
      retrieval.getByText("Reveal answer", { exact: true }),
    ).toHaveCount(3);
    const submit = page.getByRole("button", {
      name: "Submit practice response",
      exact: true,
    });
    await expect(submit).toHaveCount(6);
    await expect(submit.first()).toBeDisabled();

    if (index === 1) {
      const practice = page.locator(
        `[data-question-id="${courseId}-2:dli-from-ppfd"]`,
      );
      await expect(practice).toContainText(
        "A synthetic canopy measurement is PPFD 200",
      );
      await expect(practice.locator('input[name="value"]')).toBeVisible();
      const firstCard = retrieval.locator("details").first();
      await firstCard.locator("summary").focus();
      await page.keyboard.press("Enter");
      await expect(firstCard).toHaveAttribute("open", "");
      await expectBasicAccessibility(page);
    }

    for (const resource of lesson.resources ?? []) {
      const csv = article.locator(
        `a[href="/api/v1/courses/${courseId}/resources/${resource}"]`,
      );
      await expect(csv.first()).toBeVisible();
      const response = await page.request.get(
        `/api/v1/courses/${courseId}/resources/${resource}`,
      );
      expect(response.ok()).toBeTruthy();
      expect(response.headers()["content-type"]).toContain("text/csv");
      expect(await response.body()).toEqual(
        await readFile(
          new URL(
            `../../content/courses/${courseId}/${resource}`,
            import.meta.url,
          ),
        ),
      );
      const csvText = await response.text();
      if (resource === "labs/settlement-001-balance.csv") {
        expect(csvText).toContain("food_kcal_per_day");
        expect(csvText).toContain("no_assessed_values");
      } else if (resource === "labs/settlement-002-site-summary.csv") {
        expect(csvText).toContain("earth-subsurface");
        expect(csvText).toContain("satellite-platform");
      } else if (resource === "labs/settlement-002-multisite-balance.csv") {
        expect(csvText).toContain("mars-subsurface");
        expect(csvText).toContain("oxygen_kg_per_day");
      } else if (resource === "labs/settlement-003-site-summary.csv") {
        expect(csvText).toContain("earth-surface-rural-florida");
        expect(csvText).toContain("exceeds_settlement_002_surplus");
      } else if (resource === "labs/settlement-003-humanoid-gaps.csv") {
        expect(csvText).toContain("instrument_operation");
        expect(csvText).toContain("liquid_handling");
      } else if (resource === "labs/settlement-003-task-assignments.csv") {
        expect(csvText).toContain("S3_crew_judgement_only");
        expect(csvText).toContain("earth-subsurface");
      } else if (resource === "labs/settlement-004-deep-space-ledgers.csv") {
        expect(csvText).toContain("deep_space_radiator_sink");
        expect(csvText).toContain("physical_flight_ready=false");
      } else if (resource === "labs/settlement-004-site-summary.csv") {
        expect(csvText).toContain("deep-space-ship");
        expect(csvText).toContain("comparative_transit_ledger");
      } else if (
        resource === "labs/settlement-004-counterfactual-cap-inc.csv"
      ) {
        expect(csvText).toContain("post_cap_inc_with_fleet_relief");
        expect(csvText).toContain("PORTFOLIO_TOTAL");
      } else if (resource === "labs/settlement-005-site-summary.csv") {
        expect(csvText).toContain("within_active_14_repo_adjusted_surplus");
        expect(csvText).toContain("deep-space-ship");
      } else if (
        resource === "labs/settlement-005-counterfactual-cap-inc.csv"
      ) {
        expect(csvText).toContain("post_cap_inc_targeted_fleet_relief");
        expect(csvText).toContain("PORTFOLIO_TOTAL");
      } else if (
        resource === "labs/settlement-005-energy-thermal-overlay.csv"
      ) {
        expect(csvText).toContain("florida_compound_midday_base_kwh_d");
        expect(csvText).toContain("PORTFOLIO_TOTAL");
      } else if (resource === "labs/settlement-006-site-summary.csv") {
        expect(csvText).toContain("prefer_non_humanoid_stationary_first");
        expect(csvText).toContain("deep-space-ship");
      } else if (resource === "labs/settlement-006-closure-trade-summary.csv") {
        expect(csvText).toContain("water_matched_breakeven");
        expect(csvText).toContain("passive_radiator_290k");
      } else if (
        resource === "labs/settlement-006-energy-thermal-overlay.csv"
      ) {
        expect(csvText).toContain("bus_cea_dehum_share_of_demand_pct");
        expect(csvText).toContain("PORTFOLIO_TOTAL");
      } else if (
        resource === "labs/settlement-006-counterfactual-cap-inc.csv"
      ) {
        expect(csvText).toContain(
          "charging_saved_vs_legacy_standard_kwh_per_week",
        );
        expect(csvText).toContain("PORTFOLIO_TOTAL");
      } else if (resource === "labs/settlement-007-site-summary.csv") {
        expect(csvText).toContain("prefer_non_humanoid_stationary_first");
        expect(csvText).toContain("deep-space-ship");
      } else if (resource === "labs/settlement-007-closure-trade-summary.csv") {
        expect(csvText).toContain("deep_space_o2_pyrolysis_bosch_trade");
        expect(csvText).toContain("transient_bus_storage_study");
      } else if (
        resource === "labs/settlement-007-energy-thermal-overlay.csv"
      ) {
        expect(csvText).toContain("transient_pure_pv_li_ion_mass_kg");
        expect(csvText).toContain("PORTFOLIO_TOTAL");
      } else if (resource === "labs/crop-lineage-environment.csv") {
        expect(csvText).toContain("carrier_A");
        expect(csvText).toContain("E1_cool_22c_400ppm");
      } else {
        expect(csvText).toContain("synthetic-original");
      }
    }
  }

  await page.goto(`/#/course/${courseId}/cases`);
  const cases = page.getByRole("region", {
    name: "Case response",
    exact: true,
  });
  await expect(cases).toHaveCount(6);
  await expect(cases.first()).toContainText(
    "A synthetic proposal claims to be a closed-loop habitat",
  );
  await expect(cases.first()).toContainText("zero-point self-check");
  await expect(cases.first().getByRole("checkbox")).toHaveCount(6);
  await expect(
    cases.first().getByRole("textbox", { name: "Your response" }),
  ).toBeDisabled();
  await expect(cases.first().getByRole("checkbox").first()).toBeDisabled();
  await expect(
    page.getByRole("button", { name: "Save draft", exact: true }),
  ).toHaveCount(0);
  await expectBasicAccessibility(page);
  expect(writes).toEqual([]);
});

test("habitat ledger defaults, recovery boundaries, invalid inputs and keyboard calculation work", async ({
  page,
}) => {
  const writes = monitorApiWrites(page);
  await page.goto("/#/tools/habitat-ledger");
  await expect(
    page.getByRole("heading", { name: "Habitat ledger", exact: true }),
  ).toBeVisible();
  const expectedDefaults = [
    ["PPFD (μmol/m²/s)", "200"],
    ["Photoperiod (h/day)", "16"],
    ["Lighting power (W)", "120"],
    ["Other continuous equipment (W)", "80"],
    ["Water demand (L/day)", "40"],
    ["Recovered water (L/day)", "30"],
    ["Reservoir volume (L)", "120"],
  ] as const;
  for (const [name, value] of expectedDefaults)
    await expect(page.getByRole("spinbutton", { name })).toHaveValue(value);

  const calculate = page.getByRole("button", {
    name: "Calculate",
    exact: true,
  });
  const reset = page.getByRole("button", {
    name: "Reset example",
    exact: true,
  });
  const status = page.getByRole("status");
  await calculate.focus();
  await page.keyboard.press("Enter");
  for (const value of [
    "11.52 mol/m²/day",
    "1.92 kWh/day",
    "3.84 kWh/day",
    "10 L/day",
    "75 %",
    "12 days",
  ])
    await expect(status.getByText(value, { exact: true })).toBeVisible();
  for (const [name, id] of [
    [courseTitle, courseId],
    ["Biochemistry I: Proteins, Enzymes & Metabolism", "biochemistry"],
    ["Electrical Circuits & Instrumentation", "circuits"],
  ])
    await expect(page.getByRole("link", { name, exact: true })).toHaveAttribute(
      "href",
      `#/course/${id}`,
    );
  await expect(page.getByText(/Daily accounting only/)).toContainText(
    "not crop yield, HVAC, nutrient prescription, or life-support certification",
  );

  const ppfd = page.getByRole("spinbutton", { name: "PPFD (μmol/m²/s)" });
  await ppfd.fill("400");
  await calculate.click();
  await expect(
    status.getByText("23.04 mol/m²/day", { exact: true }),
  ).toBeVisible();
  await reset.click();
  await expect(ppfd).toHaveValue("200");
  await expect(status.locator(".tool-results")).toHaveCount(0);

  const recovered = page.getByRole("spinbutton", {
    name: "Recovered water (L/day)",
  });
  await recovered.fill("40");
  await calculate.click();
  await expect(status.getByText("100 %", { exact: true })).toBeVisible();
  await expect(
    status.getByText("Reservoir endurance", { exact: true }),
  ).toHaveCount(0);

  await recovered.fill("41");
  await calculate.click();
  await expect(page.getByRole("alert")).toContainText(
    "Recovered water cannot exceed water demand",
  );
  await reset.click();
  await ppfd.fill("-1");
  await calculate.click();
  await expect(page.getByRole("alert")).toContainText("must be at least 0");
  await reset.click();
  await ppfd.fill("");
  await calculate.click();
  await expect(page.getByRole("alert")).toContainText("finite number");
  await reset.click();
  await page
    .getByRole("spinbutton", { name: "Photoperiod (h/day)" })
    .fill("25");
  await calculate.click();
  await expect(page.getByRole("alert")).toContainText("must be at most 24");
  await reset.click();
  await ppfd.fill("1e308");
  await page
    .getByRole("spinbutton", { name: "Photoperiod (h/day)" })
    .fill("24");
  await calculate.click();
  await expect(page.getByRole("alert")).toContainText("numeric range");

  await reset.click();
  for (const name of [
    "PPFD (μmol/m²/s)",
    "Lighting power (W)",
    "Other continuous equipment (W)",
  ])
    await page.getByRole("spinbutton", { name }).fill("0");
  await calculate.click();
  for (const value of ["0 mol/m²/day", "0 kWh/day"])
    await expect(
      status.getByText(value, { exact: true }).first(),
    ).toBeVisible();
  await reset.click();
  await calculate.click();
  await expectBasicAccessibility(page);
  expect(writes).toEqual([]);
});
