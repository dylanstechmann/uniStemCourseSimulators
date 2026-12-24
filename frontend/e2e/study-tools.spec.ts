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

test("radiation detection and measurement Study Tools render accessible SVG curves with zero API writes and no mobile overflow", async ({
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
      id: "bateman-decay-counting",
      heading: "Bateman two-member decay & counting",
      svgTitle: "Synthetic two-member Bateman chain",
      tableHeader: "Time t (h)",
    },
    {
      id: "one-group-inhour-prompt-jump",
      heading: "One-group inhour & prompt jump",
      svgTitle: "One-group inhour period vs reactivity",
      tableHeader: "Reactivity ρ (pcm)",
    },
    {
      id: "counting-statistics-mda",
      heading: "Counting statistics & Currie MDA",
      svgTitle: "Currie Lc and Ld counts vs blank counts",
      tableHeader: "Background counts Nb",
    },
    {
      id: "dnbr-quality-margin",
      heading: "Quality-dependent DNBR margin",
      svgTitle: "Synthetic DNBR vs equilibrium quality",
      tableHeader: "Equilibrium quality xe",
    },
    {
      id: "natural-circulation-margin",
      heading: "Closed-loop natural-circulation margin",
      svgTitle: "Natural-circulation mass flow vs decay power",
      tableHeader: "Decay power Q̇ (MW)",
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

test("Wave 8 newly plotted Study Tools and lazy Bench Practice schematics pass WCAG 2.1 AA and mobile viewport checks", async ({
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
      id: "matrix-2x2-eigen-condition",
      heading: "2×2 matrix eigenvalues & condition number",
      svgTitle: "2×2 linear map of the unit circle",
      tableHeader: "Radius ‖Au‖₂",
    },
    {
      id: "projectile-harmonic-dynamics",
      heading: "Damped spring–mass oscillator",
      svgTitle: "Damped spring–mass free-release response x(t)",
      tableHeader: "Displacement x (m)",
    },
    {
      id: "reactor-six-factor",
      heading: "Six-factor neutron multiplication",
      svgTitle: "Six-factor keff vs. thermal utilization f",
      tableHeader: "keff",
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

  // Verify Wave 8B lazy Bench Practice schematic renders cleanly in live full-stack session
  await page.setViewportSize({ width: 1280, height: 900 });
  await page.goto("/#/bench/filter-sterilize-and-qc-a-supplemented-medium");
  await expect(
    page.getByRole("heading", { name: "Bench practice", exact: true }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Start run", exact: true }).click();
  await expect(
    page.getByRole("img", {
      name: "Supplemented medium filtration, inventory & QC schematic",
    }),
  ).toBeVisible();
  const benchA11y = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"])
    .analyze();
  expect(benchA11y.violations).toEqual([]);

  await page.setViewportSize({ width: 390, height: 844 });
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= window.innerWidth,
    ),
  ).toBe(true);

  // Verify Wave 9 Study Tool KaTeX formula rendering & 5th lazy Bench Practice schematic chunk
  await page.setViewportSize({ width: 1280, height: 900 });
  await page.goto("/#/tools/dlvo-colloid-stability");
  await expect(page.locator(".tool-equation .katex").first()).toBeVisible();
  await page.goto("/#/bench/dls-nanoparticle-sizing-and-dlvo-triage");
  await page.getByRole("button", { name: "Start run", exact: true }).click();
  await expect(
    page.getByRole("img", {
      name: "Synthetic DLS backscatter & DLVO stability schematic",
    }),
  ).toBeVisible();
  const wave9BenchA11y = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"])
    .analyze();
  expect(wave9BenchA11y.violations).toEqual([]);

  // Verify Wave 10A 6th lazy Bench Practice schematic chunk renders cleanly with WCAG 2.1 AA compliance
  await page.setViewportSize({ width: 1280, height: 900 });
  await page.goto("/#/bench/pendulum-gyro-and-forced-oscillator-triage");
  await page.getByRole("button", { name: "Start run", exact: true }).click();
  await expect(
    page.getByRole("img", {
      name: "Synthetic forced damped oscillator & Bode sweep schematic",
    }),
  ).toBeVisible();
  const wave10BenchA11y = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"])
    .analyze();
  expect(wave10BenchA11y.violations).toEqual([]);

  await page.setViewportSize({ width: 390, height: 844 });
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= window.innerWidth,
    ),
  ).toBe(true);
});

test("capstone nuclear integration Study Tools render accessible SVG curves with zero API writes and no mobile overflow", async ({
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

  for (const target of [
    {
      id: "decay-heat-shutdown-budget",
      heading: "Decay-heat shutdown budget",
      svgTitle: "Single-exponential decay-heat screening budget",
      tableHeader: "Decay heat Q(t) (MW)",
    },
    {
      id: "activation-saturation-activity",
      heading: "Activation saturation & cooling activity",
      svgTitle: "Single-product activation build-up and cooling",
      tableHeader: "Activity A(t) (TBq)",
    },
    {
      id: "fuel-pin-radial-conduction",
      heading: "Fuel-pin radial conduction",
      svgTitle: "Radial fuel-pin temperature profile",
      tableHeader: "Temperature T(r) (°C)",
    },
    {
      id: "multilayer-shield-transmission",
      heading: "Multilayer slab shield transmission",
      svgTitle: "Piecewise multilayer shield transmission",
      tableHeader: "Depth x (cm)",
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
