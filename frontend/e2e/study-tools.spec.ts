import { expect, test } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";

test("public scientific calculators work with keyboard input and accessible results", async ({
  page,
}) => {
  const writes: string[] = [];
  page.on("request", (request) => {
    if (
      request.url().includes("/api/") &&
      !["GET", "HEAD", "OPTIONS"].includes(request.method())
    )
      writes.push(request.url());
  });
  await page.goto("/#/tools/dilution");
  await expect(
    page.getByRole("heading", { name: "Study tools", exact: true }),
  ).toBeVisible();
  const calculators = page.getByRole("navigation", {
    name: "Scientific calculators",
  });
  const examples = [
    { name: "Dilution", result: "0.5 mL" },
    { name: "Buffer pH", result: "8.2" },
    { name: "Enzyme kinetics", result: "66.6667 μM/min" },
    { name: "RC charging and discharging", result: "1 s" },
    { name: "Diffusion timescale", result: "10 s" },
    { name: "Ohm’s law", result: "0.5 mA" },
  ];
  for (const example of examples) {
    const link = calculators.getByRole("link", {
      name: example.name,
      exact: true,
    });
    await link.focus();
    await page.keyboard.press("Enter");
    await expect(
      page.getByRole("heading", { name: example.name, exact: true }),
    ).toBeVisible();
    await expect(link).toHaveAttribute("aria-current", "page");
    await page.getByRole("button", { name: "Calculate", exact: true }).focus();
    await page.keyboard.press("Enter");
    await expect(
      page.getByRole("status").getByText(example.result, { exact: true }),
    ).toBeVisible();
    const accessibility = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"])
      .analyze();
    expect(accessibility.violations).toEqual([]);
  }
  await calculators
    .getByRole("link", { name: "Diffusion timescale", exact: true })
    .click();
  await page
    .getByRole("spinbutton", { name: "Diffusion distance (μm)" })
    .fill("2");
  await page
    .getByRole("spinbutton", { name: "Diffusivity (m²/s)" })
    .fill("1e-12");
  await page.getByRole("button", { name: "Calculate", exact: true }).click();
  const diffusionResults = page.getByRole("status");
  for (const [label, value] of [
    ["Characteristic diffusion time", "4 s"],
    ["Time to RMS distance on a line", "2 s"],
    ["Time to RMS distance in a plane", "1 s"],
  ]) {
    await expect(
      diffusionResults
        .locator("div")
        .filter({ hasText: label })
        .getByText(value, { exact: true }),
    ).toBeVisible();
  }

  await calculators
    .getByRole("link", { name: "Dilution", exact: true })
    .click();
  await page
    .getByRole("spinbutton", { name: "Target concentration (mM)" })
    .fill("101");
  await page.getByRole("button", { name: "Calculate", exact: true }).click();
  await expect(page.getByRole("alert")).toContainText("cannot exceed");
  expect(writes).toEqual([]);
});

test("calculator navigation and results fit a narrow screen", async ({
  page,
}) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto("/#/tools/rc");
  await expect(
    page.getByRole("heading", {
      name: "RC charging and discharging",
      exact: true,
    }),
  ).toBeVisible();
  await expect(page).toHaveURL(/#\/tools\/rc$/);
  await expect(
    page
      .getByRole("navigation", { name: "Scientific calculators" })
      .getByRole("link", { name: "RC charging and discharging", exact: true }),
  ).toHaveAttribute("aria-current", "page");
  await page.getByRole("spinbutton", { name: "Time (s)" }).fill("0.693147");
  await page.getByRole("button", { name: "Calculate", exact: true }).click();
  const results = page.getByRole("status");
  await expect(
    results
      .locator("div")
      .filter({ hasText: "Initial voltage remaining during discharge" })
      .getByText("50 %", { exact: true }),
  ).toBeVisible();
  await expect(
    results
      .locator("div")
      .filter({ hasText: "Initial energy remaining during discharge" })
      .getByText("25 %", { exact: true }),
  ).toBeVisible();
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= window.innerWidth,
    ),
  ).toBe(true);
});

test("Wave 7 bioethics and biosafety calculators render accessible SVG curves with zero API writes and no mobile overflow", async ({
  page,
}) => {
  const writes: string[] = [];
  page.on("request", (request) => {
    if (
      request.url().includes("/api/") &&
      !["GET", "HEAD", "OPTIONS"].includes(request.method())
    ) {
      writes.push(request.url());
    }
  });

  for (const target of [
    {
      id: "bioethics-dp-fdr-budget",
      heading: "Differential privacy & Bayesian FDR budget",
      svgTitle: "Bayesian PPV & FDR across prior prevalence",
      tableHeader: "PPV (%)",
    },
    {
      id: "biosafety-ach-bigelow-clearance",
      heading: "Room ACH clearance & Bigelow thermal decay",
      svgTitle: "Well-mixed room airborne clearance decay",
      tableHeader: "Remaining C(t)/C₀ (%)",
    },
  ]) {
    await page.setViewportSize({ width: 1280, height: 900 });
    await page.goto(`/#/tools/${target.id}`);
    await expect(
      page.getByRole("heading", { name: target.heading, exact: true }),
    ).toBeVisible();
    await page.getByRole("button", { name: "Calculate", exact: true }).click();
    await expect(
      page.getByRole("img", { name: target.svgTitle }),
    ).toBeVisible();
    await page.getByText("View sampled curve values").click();
    await expect(
      page.getByRole("columnheader", { name: target.tableHeader }),
    ).toBeVisible();
    const accessibility = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"])
      .analyze();
    expect(accessibility.violations).toEqual([]);

    await page.setViewportSize({ width: 390, height: 844 });
    expect(
      await page.evaluate(
        () => document.documentElement.scrollWidth <= window.innerWidth,
      ),
    ).toBe(true);
  }
  expect(writes).toEqual([]);
});
