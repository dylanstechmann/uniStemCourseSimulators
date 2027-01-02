import { existsSync, readdirSync, readFileSync } from "node:fs";
import { dirname, relative, resolve } from "node:path";
import katex from "katex";
import { describe, expect, it, vi } from "vitest";
import {
  clearStudyToolChunkCache,
  getCachedStudyToolChunkForTool,
  loadStudyToolChunkForTool,
  studyToolChunkForTool,
  studyToolChunkModuleName,
} from "./studyTools/categoryLoader";
import { studyToolCatalog } from "./studyToolCatalog";
import { buildStudyToolCurve } from "./studyToolCurves";
import { STUDY_TOOL_EQUATIONS } from "./studyToolSearchIndex";
import {
  calculateStudyTool,
  studyToolCategories,
  studyTools,
  studyToolsForCourse,
} from "./studyTools";
import type { StudyToolId } from "./studyTools";

function calculate(id: StudyToolId, overrides: Record<string, string> = {}) {
  const tool = studyTools.find((item) => item.id === id)!;
  const input = Object.fromEntries(
    [...tool.fields, ...(tool.controls ?? [])].map((field) => [
      field.id,
      field.initial,
    ]),
  );
  return calculateStudyTool(tool, { ...input, ...overrides });
}

describe("scientific study calculations", () => {
  it("balances a water interval with a shortfall, direct supply, or overflow", () => {
    const run = (overrides: Record<string, string>) =>
      calculate("water-storage-interval", overrides).map((row) => row.value);
    expect(run({})).toEqual([9, 0, 0, 2]);
    expect(run({ recovery: "0" })).toEqual([7, 2, 0, 0]);
    expect(run({ demand: "0" })).toEqual([0, 0, 3, 8]);
    expect(run({ opening: "0", capacity: "0", demand: "4" })).toEqual([
      4, 0, 2, 0,
    ]);
    expect(
      run({
        opening: "0",
        local: "0.3",
        recovery: "0",
        demand: "0.30000000000000004",
      })[1],
    ).toBe(0);
    expect(() => run({ opening: "9" })).toThrow(
      /cannot exceed storage capacity/,
    );
    expect(() => run({ recovery: "-1" })).toThrow(/at least 0/);
    expect(() => run({ local: "1e308", recovery: "1e308" })).toThrow(
      /numeric range/,
    );
  });

  it("counts shared-zone overlap and allows touching half-open bookings", () => {
    expect(calculate("workspace-overlap").map((item) => item.value)).toEqual([
      120, 135, 15,
    ]);
    expect(calculate("workspace-overlap", { startB: "120" })[2].value).toBe(0);
    expect(
      calculate("workspace-overlap", { startB: "70", durationB: "10" })[2]
        .value,
    ).toBe(10);
    expect(() => calculate("workspace-overlap", { startB: "479" })).toThrow(
      "480-minute shift",
    );
    expect(() => calculate("workspace-overlap", { durationA: "0" })).toThrow(
      "greater than",
    );
  });
  it("balances stock and diluent volume, including no dilution and a zero target", () => {
    expect(calculate("dilution").map((item) => item.value)).toEqual([
      0.5, 24.5,
    ]);
    expect(
      calculate("dilution", { target: "100" }).map((item) => item.value),
    ).toEqual([25, 0]);
    expect(
      calculate("dilution", { target: "0" }).map((item) => item.value),
    ).toEqual([0, 25]);
    expect(() => calculate("dilution", { target: "101" })).toThrow(
      /cannot exceed/,
    );
  });

  it("uses the buffer ratio without overflowing an intermediate division", () => {
    expect(calculate("buffer")[0].value).toBeCloseTo(8.2);
    expect(calculate("buffer", { base: "1", acid: "10" })[0].value).toBeCloseTo(
      6.2,
    );
    expect(
      calculate("buffer", { pka: "0", base: "1e300", acid: "1e-300" })[0].value,
    ).toBe(600);
  });

  it("gives half Vmax at Km and accepts zero substrate", () => {
    expect(
      calculate("enzyme", { substrate: "5" }).map((item) => item.value),
    ).toEqual([50, 50]);
    expect(
      calculate("enzyme", { substrate: "0" }).map((item) => item.value),
    ).toEqual([0, 0]);
    expect(
      calculate("enzyme", { substrate: "1e300", km: "1e300" })[0].value,
    ).toBe(50);
  });

  it("converts kΩ and μF to seconds and evaluates the first-order response", () => {
    const result = calculate("rc", {
      resistance: "2",
      capacitance: "5",
      time: "0.01",
    });
    expect(result[0]).toEqual({
      label: "Time constant",
      value: 0.01,
      unit: "s",
    });
    expect(result[1].value).toBeCloseTo(63.21205588);
    expect(calculate("rc", { time: "0" })[1].value).toBe(0);
  });

  it("compares normalized voltage and energy during source-free RC discharge", () => {
    const results = (time: string) =>
      calculate("rc", { time }).map((item) => item.value);
    expect(results("0")).toEqual([1, 0, 100, 100]);
    const [, charged, voltage, energy] = results("1");
    expect(charged + voltage).toBeCloseTo(100);
    expect(voltage).toBeCloseTo(36.787944);
    expect(energy).toBeCloseTo(13.533528);
    const [, , halfVoltage, quarterEnergy] = results("0.693147");
    expect(halfVoltage).toBeCloseTo(50);
    expect(quarterEnergy).toBeCloseTo(25);
    expect(results("50")[2]).toBeGreaterThan(0);
  });

  it("converts micrometres and preserves the square-distance diffusion scaling", () => {
    const baseline = calculate("diffusion")[0];
    expect(baseline.unit).toBe("s");
    expect(baseline.value).toBeCloseTo(10);
    expect(calculate("diffusion", { length: "200" })[0].value).toBeCloseTo(40);
    expect(
      calculate("diffusion", { length: "200", diffusivity: "2e-9" })[0].value,
    ).toBeCloseTo(20);
  });

  it("distinguishes the characteristic timescale from 1D and 2D RMS spreading times", () => {
    const times = (length: string) =>
      calculate("diffusion", { length, diffusivity: "1e-12" }).map(
        (item) => item.value,
      );
    expect(times("2")).toEqual([4, 2, 1]);
    expect(times("4")).toEqual([16, 8, 4]);
    expect(times("0")).toEqual([0, 0, 0]);
  });

  it("rejects a diffusion length whose square exceeds the numeric range", () => {
    expect(() => calculate("diffusion", { length: "1e300" })).toThrow(
      /numeric range/,
    );
  });

  it("uses mA and mW and preserves current direction while power remains positive", () => {
    const result = calculate("ohm", { voltage: "-5", resistance: "2" });
    expect(result[0]).toEqual({ label: "Current", value: -2.5, unit: "mA" });
    expect(result[1].value).toBe(12.5);
    expect(result[1].unit).toBe("mW");
  });

  it("distinguishes the backup power limit from stored energy during an outage", () => {
    const outputs = (overrides: Record<string, string>) =>
      calculate("habitat-outage", overrides).map((row) => row.value);
    const [required, delivered, unserved, remaining] = outputs({});
    expect(required).toBeCloseTo(2.8);
    expect(delivered).toBe(2);
    expect(unserved).toBeCloseTo(0.8);
    expect(remaining).toBe(1);
    expect(outputs({ load: "1", power: "2", energy: "3" })).toEqual([
      8, 3, 5, 0,
    ]);
    expect(outputs({ hours: "0" })).toEqual([0, 0, 0, 3]);
    expect(outputs({ power: "0", load: "1" })).toEqual([8, 0, 8, 3]);
    expect(outputs({ load: "0" })).toEqual([0, 0, 0, 3]);
    expect(() => outputs({ energy: "-1" })).toThrow(/at least 0/);
  });

  it("registers the habitat ledger defaults and related courses", () => {
    const tool = studyTools.find((item) => item.id === "habitat-ledger")!;
    expect(tool.fields.map((field) => [field.id, field.initial])).toEqual([
      ["ppfd", "200"],
      ["photoperiod", "16"],
      ["lighting", "120"],
      ["other", "80"],
      ["demand", "40"],
      ["recovered", "30"],
      ["reservoir", "120"],
    ]);
    expect(tool.courseIds).toEqual([
      "agriculture-construction-habitats",
      "biochemistry",
      "circuits",
    ]);
    expect(calculate("habitat-ledger")).toEqual([
      {
        label: "Daily light integral (DLI)",
        value: 11.52,
        unit: "mol/m²/day",
      },
      { label: "Lighting energy", value: 1.92, unit: "kWh/day" },
      { label: "Total equipment energy", value: 3.84, unit: "kWh/day" },
      { label: "Water makeup", value: 10, unit: "L/day" },
      { label: "Water recovery", value: 75, unit: "%" },
      { label: "Reservoir endurance", value: 12, unit: "days" },
    ]);
    expect(tool.assumptions).toContain("Daily accounting only");
    expect(tool.assumptions).toContain("not crop yield, HVAC");
    expect(tool.assumptions).toContain("life-support certification");
  });

  it("scales habitat light, energy and water inputs without changing their units", () => {
    const result = calculate("habitat-ledger", {
      ppfd: "100",
      photoperiod: "8",
      lighting: "60",
      other: "40",
      demand: "20",
      recovered: "15",
      reservoir: "60",
    });
    expect(result.map((item) => item.value)).toEqual([
      2.88, 0.48, 1.44, 5, 75, 12,
    ]);
    expect(result.map((item) => item.unit)).toEqual([
      "mol/m²/day",
      "kWh/day",
      "kWh/day",
      "L/day",
      "%",
      "days",
    ]);
    expect(calculate("habitat-ledger", { ppfd: "400" })[0].value).toBeCloseTo(
      23.04,
    );
    expect(
      calculate("habitat-ledger", { lighting: "240" }).map(
        (item) => item.value,
      ),
    ).toEqual([11.52, 3.84, 5.76, 10, 75, 12]);
  });

  it("accepts zero light and equipment and omits undefined full-recovery results", () => {
    expect(
      calculate("habitat-ledger", {
        ppfd: "0",
        photoperiod: "0",
        lighting: "0",
        other: "0",
      }).map((item) => item.value),
    ).toEqual([0, 0, 0, 10, 75, 12]);
    expect(calculate("habitat-ledger", { photoperiod: "24" })[0].value).toBe(
      17.28,
    );

    const fullRecovery = calculate("habitat-ledger", { recovered: "40" });
    expect(
      fullRecovery.find((item) => item.label === "Water recovery"),
    ).toEqual({ label: "Water recovery", value: 100, unit: "%" });
    expect(
      fullRecovery.some((item) => item.label === "Reservoir endurance"),
    ).toBe(false);

    const zeroDemand = calculate("habitat-ledger", {
      demand: "0",
      recovered: "0",
    });
    expect(zeroDemand.map((item) => item.label)).not.toContain(
      "Water recovery",
    );
    expect(zeroDemand.map((item) => item.label)).not.toContain(
      "Reservoir endurance",
    );
    expect(zeroDemand.every((item) => Number.isFinite(item.value))).toBe(true);
  });

  it.each([
    "ppfd",
    "photoperiod",
    "lighting",
    "other",
    "demand",
    "recovered",
    "reservoir",
  ])("rejects a negative habitat input: %s", (field) => {
    expect(() => calculate("habitat-ledger", { [field]: "-1" })).toThrow(
      /at least 0/,
    );
  });

  it.each(["", "NaN", "Infinity", "-Infinity"])(
    "rejects a missing or nonfinite habitat input: %s",
    (value) => {
      expect(() => calculate("habitat-ledger", { ppfd: value })).toThrow(
        /finite number/,
      );
    },
  );

  it("rejects impossible habitat schedules, recovery and numeric overflow", () => {
    expect(() => calculate("habitat-ledger", { photoperiod: "24.01" })).toThrow(
      /at most 24/,
    );
    expect(() => calculate("habitat-ledger", { recovered: "41" })).toThrow(
      /cannot exceed water demand/,
    );
    expect(() =>
      calculate("habitat-ledger", { ppfd: "1e308", photoperiod: "24" }),
    ).toThrow(/numeric range/);
  });

  it.each([
    ["dilution", { stock: "0" }],
    ["buffer", { acid: "0" }],
    ["enzyme", { substrate: "-1" }],
    ["rc", { capacitance: "0" }],
    ["diffusion", { diffusivity: "-1" }],
    ["ohm", { resistance: "0" }],
    ["buffer", { pka: "" }],
    ["enzyme", { vmax: "Infinity" }],
    ["ohm", { voltage: "1e300", resistance: "1e-300" }],
  ] as [StudyToolId, Record<string, string>][])(
    "rejects invalid or nonfinite %s calculations",
    (id, input) => {
      expect(() => calculate(id, input)).toThrow();
    },
  );
});

describe("materials and chemical engineering study tools", () => {
  it("registers the study tools and their engineering course relationships", () => {
    expect(studyTools).toHaveLength(91);
    expect(
      studyTools.find((tool) => tool.id === "water-storage-interval")
        ?.courseIds,
    ).toEqual([
      "agriculture-construction-habitats",
      "chemical-engineering-foundations",
    ]);
    expect(
      studyTools.find((tool) => tool.id === "crystal-diffraction")?.courseIds,
    ).toEqual(["materials-science"]);
    expect(
      studyTools.find((tool) => tool.id === "stream-balance")?.courseIds,
    ).toEqual(["chemical-engineering-foundations"]);
    expect(
      studyTools.find((tool) => tool.id === "tolerance-stack")?.courseIds,
    ).toEqual(["materials-engineering-fabrication"]);
    expect(
      studyTools.find((tool) => tool.id === "process-capability")?.courseIds,
    ).toEqual([
      "materials-engineering-fabrication",
      "chemical-process-design-scale-up",
      "lab-quality-systems",
      "systems-reliability-safety-engineering",
    ]);
  });

  it("recomputes cubic spacing and Bragg angles and preserves angular scaling", () => {
    const baseline = calculate("crystal-diffraction");
    const expectedTheta = Math.asin(0.154 / (2 * 0.4)) * (180 / Math.PI);
    expect(baseline[0]).toEqual({
      label: "Cubic interplanar spacing d",
      value: 0.4,
      unit: "nm",
    });
    expect(baseline[1].value).toBeCloseTo(expectedTheta, 12);
    expect(baseline[2].value).toBeCloseTo(2 * expectedTheta, 12);

    const scaled = calculate("crystal-diffraction", {
      a: "0.8",
      wavelength: "0.308",
    });
    expect(scaled[0].value).toBeCloseTo(0.8, 12);
    expect(scaled[1].value).toBeCloseTo(expectedTheta, 12);
    expect(scaled[2].value).toBeCloseTo(2 * expectedTheta, 12);

    const d210 = calculate("crystal-diffraction", {
      h: "2",
      k: "1",
      l: "0",
    });
    expect(d210[0].value).toBeCloseTo(0.4 / Math.sqrt(5), 12);
  });

  it("accepts zero indices and the lambda equals 2d grazing boundary", () => {
    const boundary = calculate("crystal-diffraction", {
      h: "0",
      k: "0",
      l: "1",
      wavelength: "0.8",
    });
    expect(boundary.map((item) => item.value)).toEqual([0.4, 90, 180]);
    expect(() =>
      calculate("crystal-diffraction", { wavelength: "0.8000001" }),
    ).toThrow(/cannot exceed 2d/);
  });

  it.each(["h", "k", "l"])(
    "rejects negative and fractional Miller index %s",
    (field) => {
      expect(() => calculate("crystal-diffraction", { [field]: "-1" })).toThrow(
        /at least 0/,
      );
      expect(() =>
        calculate("crystal-diffraction", { [field]: "1.5" }),
      ).toThrow(/integer/);
    },
  );

  it("rejects missing, nonfinite, zero-family and overflow diffraction inputs", () => {
    expect(() =>
      calculate("crystal-diffraction", { h: "0", k: "0", l: "0" }),
    ).toThrow(/cannot all be zero/);
    for (const value of ["", "NaN", "Infinity", "-Infinity"])
      expect(() =>
        calculate("crystal-diffraction", { wavelength: value }),
      ).toThrow(/finite number/);
    expect(() => calculate("crystal-diffraction", { a: "0" })).toThrow(
      /greater than 0/,
    );
    expect(() => calculate("crystal-diffraction", { wavelength: "0" })).toThrow(
      /greater than 0/,
    );
    expect(() =>
      calculate("crystal-diffraction", {
        a: "1e308",
        h: "1.7e308",
        k: "1.7e308",
        l: "1.7e308",
      }),
    ).toThrow(/numeric range/);
    expect(() =>
      calculate("crystal-diffraction", {
        a: "1e-308",
        h: "1e308",
        wavelength: "1e-308",
      }),
    ).toThrow(/numeric range|cannot exceed 2d/);
  });

  it("recomputes one-to-one reactive flows and scales every flow linearly", () => {
    expect(calculate("stream-balance")).toEqual([
      { label: "A in", value: 80, unit: "mol/h" },
      { label: "A out", value: 40, unit: "mol/h" },
      { label: "B formed", value: 40, unit: "mol/h" },
      { label: "B product", value: 36, unit: "mol/h" },
      { label: "B unrecovered", value: 4, unit: "mol/h" },
      {
        label: "A balance closure residual",
        value: 0,
        unit: "mol/h",
      },
    ]);
    const scaled = calculate("stream-balance", { feed: "250" });
    expect(scaled.map((item) => item.value)).toEqual([
      200, 100, 100, 90, 10, 0,
    ]);
    const independent = calculate("stream-balance", {
      feed: "120",
      feedFraction: "0.25",
      conversion: "0.2",
      recovery: "0.75",
    });
    expect(independent.map((item) => item.value)).toEqual([
      30, 24, 6, 4.5, 1.5, 0,
    ]);
  });

  it("keeps zero flow, conversion and recovery distinct from missing data", () => {
    expect(
      calculate("stream-balance", { feed: "0" }).map((item) => item.value),
    ).toEqual([0, 0, 0, 0, 0, 0]);
    expect(
      calculate("stream-balance", { conversion: "0" }).map(
        (item) => item.value,
      ),
    ).toEqual([80, 80, 0, 0, 0, 0]);
    expect(
      calculate("stream-balance", { recovery: "0" }).map((item) => item.value),
    ).toEqual([80, 40, 40, 0, 40, 0]);
    expect(() => calculate("stream-balance", { feed: "" })).toThrow(
      /finite number/,
    );
    expect(() => calculate("stream-balance", { feed: "-1" })).toThrow(
      /at least 0/,
    );
    expect(
      calculate("stream-balance", {
        feed: "1e308",
        feedFraction: "1",
        conversion: "1",
        recovery: "1",
      }).every((item) => Number.isFinite(item.value)),
    ).toBe(true);
  });

  it.each(["feedFraction", "conversion", "recovery"])(
    "validates the cross-field fraction domain for %s",
    (field) => {
      expect(() => calculate("stream-balance", { [field]: "-0.01" })).toThrow(
        /at least 0/,
      );
      expect(() => calculate("stream-balance", { [field]: "1.01" })).toThrow(
        /at most 1/,
      );
      expect(() =>
        calculate("stream-balance", { [field]: "Infinity" }),
      ).toThrow(/finite number/);
    },
  );

  it("always computes worst case and gates conditional RSS on independence", () => {
    const defaults = calculate("tolerance-stack");
    expect(defaults).toEqual([
      { label: "Nominal total", value: 60, unit: "mm" },
      {
        label: "Worst-case tolerance (±)",
        value: 0.6000000000000001,
        unit: "mm",
      },
    ]);
    const independent = calculate("tolerance-stack", {
      variationModel: "independent",
    });
    expect(independent.slice(0, 2)).toEqual(defaults);
    expect(independent[2].label).toContain("Conditional independent RSS");
    expect(independent[2].value).toBeCloseTo(Math.sqrt(0.14), 12);

    const scaled = calculate("tolerance-stack", {
      x1: "20",
      x2: "40",
      x3: "60",
      t1: "0.2",
      t2: "0.4",
      t3: "0.6",
      variationModel: "independent",
    });
    expect(scaled[0].value).toBe(120);
    expect(scaled[1].value).toBeCloseTo(1.2, 12);
    expect(scaled[2].value).toBeCloseTo(2 * Math.sqrt(0.14), 12);
  });

  it("handles signed and zero stack values and rejects invalid or overflowing stacks", () => {
    const zero = calculate("tolerance-stack", {
      x1: "0",
      x2: "-10",
      x3: "10",
      t1: "0",
      t2: "0",
      t3: "0",
      variationModel: "independent",
    });
    expect(zero.map((item) => item.value)).toEqual([0, 0, 0]);
    expect(() => calculate("tolerance-stack", { t1: "-0.1" })).toThrow(
      /at least 0/,
    );
    expect(() => calculate("tolerance-stack", { x1: "NaN" })).toThrow(
      /finite number/,
    );
    expect(() =>
      calculate("tolerance-stack", { x1: "1e308", x2: "1e308" }),
    ).toThrow(/numeric range/);
    expect(() =>
      calculate("tolerance-stack", {
        t1: "1e308",
        t2: "1e308",
        t3: "1e308",
        variationModel: "independent",
      }),
    ).toThrow(/numeric range/);
    expect(() =>
      calculate("tolerance-stack", { variationModel: "assumed" }),
    ).toThrow(/Select a declared/);
  });

  it("omits process indices for unknown or unstable states and recomputes stable Cp/Cpk", () => {
    expect(calculate("process-capability")).toEqual([]);
    expect(
      calculate("process-capability", { processState: "unstable" }),
    ).toEqual([]);
    const stable = calculate("process-capability", { processState: "stable" });
    expect(stable.map((item) => item.label)).toEqual([
      "Cp (declared stable process)",
      "Cpk (declared stable process)",
    ]);
    expect(stable[0].value).toBeCloseTo((60 - 40) / (6 * 2), 12);
    expect(stable[1].value).toBeCloseTo(
      Math.min(60 - 50, 50 - 40) / (3 * 2),
      12,
    );
    const scaled = calculate("process-capability", {
      mean: "100",
      sd: "4",
      lsl: "80",
      usl: "120",
      processState: "stable",
    });
    expect(scaled[0].value).toBeCloseTo(stable[0].value, 12);
    expect(scaled[1].value).toBeCloseTo(stable[1].value, 12);
    const offCenter = calculate("process-capability", {
      mean: "55",
      processState: "stable",
    });
    expect(offCenter[0].value).toBeCloseTo(5 / 3, 12);
    expect(offCenter[1].value).toBeCloseTo(5 / 6, 12);
  });

  it("validates process fields in every state and rejects numeric overflow", () => {
    for (const state of ["unknown", "unstable", "stable"]) {
      expect(() =>
        calculate("process-capability", { sd: "0", processState: state }),
      ).toThrow(/greater than 0/);
      expect(() =>
        calculate("process-capability", {
          lsl: "60",
          usl: "40",
          processState: state,
        }),
      ).toThrow(/less than USL/);
      expect(() =>
        calculate("process-capability", {
          lsl: "40",
          usl: "40",
          processState: state,
        }),
      ).toThrow(/less than USL/);
      expect(() =>
        calculate("process-capability", {
          mean: "Infinity",
          processState: state,
        }),
      ).toThrow(/finite number/);
    }
    expect(() =>
      calculate("process-capability", {
        lsl: "-1e308",
        usl: "1e308",
        processState: "stable",
      }),
    ).toThrow(/numeric range/);
    expect(() =>
      calculate("process-capability", { processState: "inferred" }),
    ).toThrow(/Select a declared/);
  });
});

describe("storage vs generation dispatch and booking custody tool", () => {
  const byLabel = (overrides: Record<string, string> = {}) =>
    Object.fromEntries(
      calculate("storage-vs-generation-dispatch", overrides).map((item) => [
        item.label,
        item.value,
      ]),
    );

  it("registers course links and separates storage-limited from generation-limited outcomes", () => {
    const tool = studyTools.find(
      (item) => item.id === "storage-vs-generation-dispatch",
    )!;
    expect(tool.courseIds).toEqual([
      "agriculture-construction-habitats",
      "robotics",
    ]);
    expect(tool.assumptions).toContain("half-open intervals [start, end)");
    expect(tool.assumptions).toContain("zero physical actuation");

    const baseline = byLabel();
    expect(baseline).toEqual({
      "Interval 1 unmet load": 0,
      "Interval 1 carry into storage": 4,
      "Interval 1 spilled energy": 5,
      "Interval 2 delivered load": 5,
      "Interval 2 unmet load": 2,
      "Interval 2 closing storage": 0,
      "Interval 2 spilled energy": 0,
      "Inert task spill margin": 2,
      "Same-zone booking overlap": 15,
      "Custody sequence complete (1=yes, 0=no)": 0,
      "Bookkeeping release admissible (1=yes, 0=no)": 0,
    });

    // Raising Interval 1 generation at fixed 4 kWh storage only increases spill; Interval 2 unmet stays 2 kWh.
    const moreGen1 = byLabel({ gen1: "14" });
    expect(moreGen1["Interval 1 spilled energy"]).toBe(7);
    expect(moreGen1["Interval 2 unmet load"]).toBe(2);

    // Raising storage capacity from 4 to 6 kWh carries surplus into Interval 2 and eliminates the shortfall.
    const moreStorage = byLabel({ capacity: "6" });
    expect(moreStorage["Interval 1 carry into storage"]).toBe(6);
    expect(moreStorage["Interval 1 spilled energy"]).toBe(3);
    expect(moreStorage["Interval 2 unmet load"]).toBe(0);
    expect(moreStorage["Inert task spill margin"]).toBe(0);

    // Raising Interval 2 generation from 1 to 3 kWh removes the shortfall even at 4 kWh storage.
    const moreGen2 = byLabel({ gen2: "3" });
    expect(moreGen2["Interval 2 delivered load"]).toBe(7);
    expect(moreGen2["Interval 2 unmet load"]).toBe(0);
  });

  it("requires non-negative spill margin, touching half-open zone bookings and complete custody sequence", () => {
    // Touching [60, 120) and [120, 180) has zero overlap, but pending human review still blocks release.
    const touchingPending = byLabel({ zoneStart: "120" });
    expect(touchingPending["Same-zone booking overlap"]).toBe(0);
    expect(touchingPending["Custody sequence complete (1=yes, 0=no)"]).toBe(0);
    expect(
      touchingPending["Bookkeeping release admissible (1=yes, 0=no)"],
    ).toBe(0);

    // Missing prior release also blocks release.
    const missingRelease = byLabel({
      zoneStart: "120",
      custodySequence: "acquire-without-release",
    });
    expect(missingRelease["Custody sequence complete (1=yes, 0=no)"]).toBe(0);
    expect(missingRelease["Bookkeeping release admissible (1=yes, 0=no)"]).toBe(
      0,
    );

    // Complete acquire -> release -> human review with touching bookings and spill fit admits bookkeeping release.
    const admitted = byLabel({
      zoneStart: "120",
      custodySequence: "acquire-release-human-review",
    });
    expect(admitted["Same-zone booking overlap"]).toBe(0);
    expect(admitted["Custody sequence complete (1=yes, 0=no)"]).toBe(1);
    expect(admitted["Bookkeeping release admissible (1=yes, 0=no)"]).toBe(1);

    // Complete custody still stays blocked if zone intervals overlap (crew-compatible but same-zone conflict).
    const zoneConflict = byLabel({
      custodySequence: "acquire-release-human-review",
    });
    expect(zoneConflict["Same-zone booking overlap"]).toBe(15);
    expect(zoneConflict["Bookkeeping release admissible (1=yes, 0=no)"]).toBe(
      0,
    );

    // Complete custody and touching bookings stay blocked if inert energy exceeds Interval 1 spilled energy.
    const exceedsSpill = byLabel({
      capacity: "6",
      inertEnergy: "4",
      zoneStart: "120",
      custodySequence: "acquire-release-human-review",
    });
    expect(exceedsSpill["Inert task spill margin"]).toBe(-1);
    expect(exceedsSpill["Bookkeeping release admissible (1=yes, 0=no)"]).toBe(
      0,
    );
  });

  it("rejects opening above capacity, shift overflow, invalid custody and non-finite inputs", () => {
    expect(() => byLabel({ opening: "5", capacity: "4" })).toThrow(
      /Opening storage cannot exceed storage capacity/,
    );
    expect(() => byLabel({ zoneStart: "450", zoneDuration: "40" })).toThrow(
      /480-minute shift/,
    );
    expect(() => byLabel({ inertDuration: "0" })).toThrow(/greater than 0/);
    expect(() => byLabel({ custodySequence: "auto-actuate" })).toThrow(
      /declared custody handoff sequence/,
    );
    expect(() => byLabel({ gen1: "Infinity" })).toThrow(/finite number/);
    expect(() =>
      byLabel({ gen1: "1e308", opening: "1e308", capacity: "1e308" }),
    ).toThrow(/numeric range/);
  });
});

describe("Wave 4 cross-track study tools", () => {
  it("categorizes every tool across the 4 track groups and resolves course-linked tools", () => {
    expect(studyTools).toHaveLength(91);
    expect(new Set(studyTools.flatMap((tool) => tool.courseIds)).size).toBe(
      116,
    );
    const validCategories = new Set(studyToolCategories.map((item) => item.id));
    for (const tool of studyTools) {
      expect(validCategories.has(tool.category)).toBe(true);
      expect(tool.courseIds.length).toBeGreaterThan(0);
    }
    expect(studyToolsForCourse("biophysics").map((tool) => tool.id)).toEqual([
      "wlc-polymer-force",
      "nernst-ghk-membrane",
      "boltzmann-partition-quantum-well",
      "optics-abbe-gaussian-snr",
      "protein-folding-spr-library",
      "imaging-ct-mri-ultrasound-snr",
      "cryo-vitrification-warming-osmotic",
      "neuro-hodgkin-huxley-cable-length",
    ]);
    expect(
      studyToolsForCourse("nuclear-engineering").map((tool) => tool.id),
    ).toEqual([
      "reactor-six-factor",
      "gamma-shielding-attenuation",
      "bateman-decay-counting",
      "one-group-inhour-prompt-jump",
      "plasma-lawson-vacuum-conductance",
    ]);
    expect(studyToolsForCourse("nonexistent-course")).toEqual([]);
  });

  it("computes worm-like chain entropic stretching force and rejects z >= Lc", () => {
    const res = calculate("wlc-polymer-force");
    expect(res[0].value).toBeCloseTo(4.141947, 5);
    expect(res[1].value).toBeCloseTo(0.5, 6);
    expect(res[2].value).toBeCloseTo(0.103548675, 6);
    expect(res[3].value).toBeCloseTo(0.00012425841, 7);
    expect(res[4].value).toBe(100);
    expect(calculate("wlc-polymer-force", { extension: "0" })[2].value).toBe(0);
    expect(() => calculate("wlc-polymer-force", { extension: "1000" })).toThrow(
      /strictly less than contour length/,
    );
  });

  it("computes Nernst equilibrium and GHK membrane potential and converges to EK when PNa/PK = 0", () => {
    const res = calculate("nernst-ghk-membrane");
    expect(res[0].value).toBeCloseTo(26.7266, 3);
    expect(res[1].value).toBeCloseTo(-89.058, 2);
    expect(res[2].value).toBeCloseTo(66.598, 2);
    expect(res[3].value).toBeCloseTo(-68.568, 2);
    const kOnly = calculate("nernst-ghk-membrane", { pNaRatio: "0" });
    expect(kOnly[3].value).toBeCloseTo(kOnly[1].value, 6);
  });

  it("evaluates aqueous DLVO repulsion vs attraction and shows salt screening destabilization", () => {
    const lowSalt = calculate("dlvo-colloid-stability");
    expect(lowSalt[0].value).toBeCloseTo(3.04, 5);
    expect(lowSalt[1].value).toBeGreaterThan(20);
    expect(lowSalt[2].value).toBeLessThan(-4);
    expect(lowSalt[3].value).toBeGreaterThan(15);
    const highSalt = calculate("dlvo-colloid-stability", {
      ionicStrength: "0.15",
    });
    expect(highSalt[0].value).toBeCloseTo(0.784925, 4);
    expect(highSalt[3].value).toBeLessThan(0);
  });

  it("evaluates scaffold Gibson-Ashby modulus, hydrolytic decay, and Darcy perfusion velocity", () => {
    const res = calculate("scaffold-porosity-modulus");
    expect(res[0].value).toBeCloseTo(4, 6);
    expect(res[1].value).toBeCloseTo(4 * Math.exp(-0.56), 5);
    expect(res[2].value).toBeCloseTo(4 * Math.exp(-0.56) + 1.5, 5);
    expect(res[3].value).toBeCloseTo(0.5, 6);
    expect(res[4].value).toBeCloseTo(Math.LN2 / 0.02, 5);
    const nonDegrading = calculate("scaffold-porosity-modulus", {
      decayRate: "0",
    });
    expect(nonDegrading).toHaveLength(4);
    expect(nonDegrading[1].value).toBeCloseTo(4, 6);
  });

  it("computes six-factor neutron multiplication, pcm/dollar reactivity, and prompt margin", () => {
    const res = calculate("reactor-six-factor");
    expect(res[0].value).toBeCloseTo(1.2263592, 6);
    expect(res[1].value).toBeCloseTo(1.0007091072, 6);
    expect(res[2].value).toBeCloseTo(70.8605, 3);
    expect(res[3].value).toBeCloseTo(0.109016, 4);
    expect(res[4].value).toBeCloseTo(579.1395, 3);
  });

  it("computes gamma attenuation optical thickness, HVL/TVL, and buildup-adjusted transmission", () => {
    const res = calculate("gamma-shielding-attenuation");
    expect(res[0].value).toBeCloseTo(2.31, 6);
    expect(res[1].value).toBeCloseTo(Math.LN2 / 0.77, 5);
    expect(res[2].value).toBeCloseTo(Math.LN10 / 0.77, 5);
    expect(res[3].value).toBeCloseTo(100 * Math.exp(-2.31), 4);
    expect(res[4].value).toBeCloseTo(150 * Math.exp(-2.31), 4);
    expect(res[5].value).toBeCloseTo(150 * Math.exp(-2.31), 4);
  });

  it("computes Carnot limit, irreversible entropy generation, and zero Sgen at reversible limit", () => {
    const res = calculate("carnot-rankine-cycle");
    expect(res[0].value).toBeCloseTo(66.6667, 3);
    expect(res[1].value).toBeCloseTo(40, 5);
    expect(res[2].value).toBeCloseTo(400, 5);
    expect(res[3].value).toBeCloseTo(600, 5);
    expect(res[4].value).toBeCloseTo(8 / 9, 5);
    expect(
      calculate("carnot-rankine-cycle", { fractionCarnot: "1" })[4].value,
    ).toBe(0);
    expect(() => calculate("carnot-rankine-cycle", { tCold: "900" })).toThrow(
      /strictly less than hot reservoir/,
    );
  });

  it("switches between laminar 64/Re and declared turbulent Darcy friction factor in pipe flow", () => {
    const turbulent = calculate("pipe-reynolds-darcy");
    expect(turbulent[0].value).toBeCloseTo(5000, 5);
    expect(turbulent[1].value).toBeCloseTo(0.03, 6);
    expect(turbulent[2].value).toBeCloseTo(1875, 5);
    expect(turbulent[3].value).toBeCloseTo(2.356194, 4);
    expect(turbulent[5].value).toBeCloseTo(5e6, 2);

    const laminar = calculate("pipe-reynolds-darcy", { velocity: "0.1" });
    expect(laminar[0].value).toBeCloseTo(1000, 5);
    expect(laminar[1].value).toBeCloseTo(0.064, 6);
    expect(laminar[2].value).toBeCloseTo(160, 5);
  });

  it("compares simply-supported vs cantilever rectangular beam bending stress and deflection", () => {
    const simple = calculate("beam-bending-deflection");
    expect(simple[0].value).toBeCloseTo(416.6667, 3);
    expect(simple[1].value).toBeCloseTo(500, 5);
    expect(simple[2].value).toBeCloseTo(6, 5);
    expect(simple[3].value).toBeCloseTo(0.2, 5);
    expect(simple[4].value).toBeCloseTo(10000, 3);
    expect(simple[5].value).toBeCloseTo(250 / 6, 4);

    const cantilever = calculate("beam-bending-deflection", {
      supportType: "cantilever",
    });
    expect(cantilever[1].value).toBeCloseTo(2000, 5);
    expect(cantilever[2].value).toBeCloseTo(24, 5);
    expect(cantilever[3].value).toBeCloseTo(3.2, 5);
    expect(() =>
      calculate("beam-bending-deflection", { supportType: "fixed-fixed" }),
    ).toThrow(/declared beam support/);
  });

  it("evaluates underdamped and critically/overdamped second-order control response", () => {
    const underdamped = calculate("second-order-control-response");
    expect(underdamped[0].value).toBeCloseTo(8.660254, 4);
    expect(underdamped[1].value).toBeCloseTo(16.30335, 3);
    expect(underdamped[2].value).toBeCloseTo(0.36276, 4);
    expect(underdamped[3].value).toBeCloseTo(0.8, 6);
    expect(underdamped[4].value).toBeCloseTo(1.1547, 4);

    const critical = calculate("second-order-control-response", { zeta: "1" });
    expect(critical).toHaveLength(3);
    expect(critical[0].value).toBeCloseTo(10, 6);
    expect(critical[1].value).toBe(0);
    expect(critical[2].value).toBeCloseTo(0.4, 6);
  });

  it("computes ADC quantization step, SQNR, Nyquist ratio, settling time, and enforces integer bits", () => {
    const res = calculate("adc-quantization-nyquist");
    expect(res[0].value).toBeCloseTo(3300 / 4096, 5);
    expect(res[1].value).toBeCloseTo(3300 / 4096 / Math.sqrt(12), 5);
    expect(res[2].value).toBeCloseTo(74.0081, 3);
    expect(res[3].value).toBeCloseTo(5, 6);
    expect(res[4].value).toBeCloseTo(0.5 * 13 * Math.LN2, 5);
    expect(() =>
      calculate("adc-quantization-nyquist", { bits: "12.5" }),
    ).toThrow(/must be an integer/);
  });
});

describe("Wave 5 full-catalog study tools", () => {
  it("evaluates Hill receptor-ligand occupancy, pKd, and EC90/EC10 span", () => {
    const res = calculate("dose-response-hill-binding");
    expect(res[0].value).toBeCloseTo(200 / 3, 4);
    expect(res[1].value).toBeCloseTo(200 / 3, 4);
    expect(res[2].value).toBeCloseTo(-Math.log10(50e-9), 5);
    expect(res[3].value).toBeCloseTo(81, 5);
    expect(
      calculate("dose-response-hill-binding", { hillN: "2" })[3].value,
    ).toBeCloseTo(9, 5);
    expect(
      calculate("dose-response-hill-binding", { ligand: "0" })[0].value,
    ).toBe(0);
  });

  it("computes population doublings, cumulative PDL, doubling time, and split ratio", () => {
    const res = calculate("cell-population-doublings-passage");
    expect(res[0].value).toBeCloseTo(3, 6);
    expect(res[1].value).toBeCloseTo(13, 6);
    expect(res[2].value).toBeCloseTo(Math.log(8) / 72, 6);
    expect(res[3].value).toBeCloseTo(24, 6);
    expect(res[4].value).toBeCloseTo(8, 6);
    const declining = calculate("cell-population-doublings-passage", {
      finalCells: "1",
    });
    expect(declining).toHaveLength(4);
    expect(declining[0].value).toBeCloseTo(-1, 6);
  });

  it("computes Hardy-Weinberg allele frequencies, expected counts, and 1-df chi-square", () => {
    const res = calculate("hardy-weinberg-chi-square");
    expect(res[0].value).toBeCloseTo(0.65, 6);
    expect(res[1].value).toBeCloseTo(0.35, 6);
    expect(res[2].value).toBeCloseTo(42.25, 5);
    expect(res[3].value).toBeCloseTo(45.5, 5);
    expect(res[4].value).toBeCloseTo(12.25, 5);
    expect(res[7].value).toBeCloseTo(1.46118, 4);
    expect(() =>
      calculate("hardy-weinberg-chi-square", { nAA: "0", nAa: "0", naa: "0" }),
    ).toThrow(/greater than 0/);
    expect(() =>
      calculate("hardy-weinberg-chi-square", { nAA: "1.5" }),
    ).toThrow(/must be an integer/);
  });

  it("computes Beer-Lambert transmittance, concentration, LOD, and LOQ", () => {
    const res = calculate("beer-lambert-lod-calibration");
    expect(res[0].value).toBeCloseTo(10 ** -0.45 * 100, 4);
    expect(res[1].value).toBeCloseTo(30, 5);
    expect(res[2].value).toBeCloseTo(0.44, 5);
    expect(res[3].value).toBeCloseTo(1.33333, 4);
  });

  it("scales Arrhenius kinetics and Q10 across temperatures", () => {
    const res = calculate("arrhenius-eyring-kinetics");
    expect(res[0].value).toBeCloseTo(2.55095, 4);
    expect(res[1].value).toBeCloseTo(0.00255095, 6);
    expect(res[2].value).toBeCloseTo(Math.LN2 / res[1].value, 4);
    expect(res[3].value).toBeCloseTo(2.193, 2);
    expect(res[4].value).toBeCloseTo(60 / 4.184, 4);
  });

  it("computes series RLC resonant frequency, reactance balance, Q, and bandwidth", () => {
    const res = calculate("rlc-impedance-resonance");
    expect(res[0].value).toBeCloseTo(1591.5494, 2);
    expect(res[3].value).toBeCloseTo(100, 2);
    expect(Math.abs(res[4].value)).toBeLessThan(0.01);
    expect(res[5].value).toBeCloseTo(1, 6);
    expect(res[6].value).toBeCloseTo(1591.5494, 2);
  });

  it("compares inverting vs non-inverting op-amp signal gain while keeping noise-gain bandwidth", () => {
    const nonInv = calculate("opamp-gain-gbw-margin");
    expect(nonInv[0].value).toBeCloseTo(10, 6);
    expect(nonInv[1].value).toBeCloseTo(10, 6);
    expect(nonInv[2].value).toBeCloseTo(1000, 5);
    expect(nonInv[3].value).toBeCloseTo(397.887, 2);

    const inv = calculate("opamp-gain-gbw-margin", { topology: "inverting" });
    expect(inv[0].value).toBeCloseTo(-9, 6);
    expect(inv[1].value).toBeCloseTo(10, 6);
    expect(inv[2].value).toBeCloseTo(1000, 5);
    expect(() =>
      calculate("opamp-gain-gbw-margin", { topology: "open-loop" }),
    ).toThrow(/feedback topology/);
  });

  it("evaluates synchronous digital setup/hold slacks, fmax, and CMOS dynamic power", () => {
    const res = calculate("digital-logic-timing-power");
    expect(res[0].value).toBeCloseTo(8, 6);
    expect(res[1].value).toBeCloseTo(2, 6);
    expect(res[2].value).toBeCloseTo(0.7, 6);
    expect(res[3].value).toBeCloseTo(125, 5);
    expect(res[4].value).toBeCloseTo(3.24, 5);
  });

  it("computes damped spring-mass oscillator frequency, damping ratio, energy, and ωd", () => {
    const res = calculate("projectile-harmonic-dynamics");
    expect(res[0].value).toBeCloseTo(10, 6);
    expect(res[1].value).toBeCloseTo((2 * Math.PI) / 10, 5);
    expect(res[2].value).toBeCloseTo(40, 6);
    expect(res[3].value).toBeCloseTo(0.1, 6);
    expect(res[4].value).toBeCloseTo(1, 6);
    expect(res[5].value).toBeCloseTo(10, 6);
    expect(res[6].value).toBeCloseTo(10 * Math.sqrt(0.99), 5);
  });

  it("computes 2x2 matrix real/complex eigenvalues, singular values, and condition number", () => {
    const real = calculate("matrix-2x2-eigen-condition");
    expect(real[0].value).toBe(7);
    expect(real[1].value).toBe(10);
    expect(real[3].value).toBeCloseTo(5, 6);
    expect(real[4].value).toBeCloseTo(2, 6);
    expect(real[7].value).toBeCloseTo(2.618034, 4);

    const rot = calculate("matrix-2x2-eigen-condition", {
      a: "0",
      b: "-1",
      c: "1",
      d: "0",
    });
    expect(rot[3].label).toContain("real part");
    expect(rot[3].value).toBe(0);
    expect(rot[4].value).toBeCloseTo(1, 6);
    expect(rot[7].value).toBeCloseTo(1, 6);
  });

  it("compares Forward Euler vs RK4 stability and error on Dahlquist decay", () => {
    const res = calculate("numerical-ode-stability-error");
    expect(res[0].value).toBeCloseTo(0.5, 6);
    expect(res[1].value).toBeCloseTo(0.5, 6);
    expect(res[2].value).toBeCloseTo(Math.exp(-2), 6);
    expect(res[3].value).toBeCloseTo(0.0625, 6);
    expect(res[6].value).toBeLessThan(res[4].value);
    expect(() =>
      calculate("numerical-ode-stability-error", { stepsN: "4.5" }),
    ).toThrow(/must be an integer/);
  });

  it("computes standard error, 95% CI half-width, Cohen's d, and 80%-power sample size", () => {
    const res = calculate("sample-size-confidence-interval");
    expect(res[0].value).toBeCloseTo(2, 6);
    expect(res[1].value).toBeCloseTo(3.91993, 4);
    expect(res[2].value).toBeCloseTo(0.5, 6);
    expect(res[3].value).toBe(63);
    expect(() =>
      calculate("sample-size-confidence-interval", { nCurrent: "25.5" }),
    ).toThrow(/must be an integer/);
  });

  it("compares exponential vs logistic growth and computes inflection time", () => {
    const res = calculate("exponential-logistic-growth");
    expect(res[0].value).toBeCloseTo(10 * Math.exp(4), 4);
    expect(res[1].value).toBeCloseTo(1000 / (1 + 99 * Math.exp(-4)), 4);
    expect(res[2].value).toBeCloseTo(Math.LN2 / 0.2, 5);
    expect(res[4].value).toBeCloseTo(Math.log(99) / 0.2, 4);
  });

  it("computes solid circular shaft torsion, twist angle, von Mises stress, and yield margin", () => {
    const res = calculate("bolt-preload-shaft-torsion");
    expect(res[0].value).toBeCloseTo(((Math.PI * 0.025 ** 4) / 32) * 1e8, 5);
    expect(res[1].value).toBeCloseTo(20.3718, 3);
    expect(res[2].value).toBeCloseTo(65.1899, 3);
    expect(res[3].value).toBeCloseTo(1.89119, 3);
    expect(res[4].value).toBeCloseTo(114.731, 2);
    expect(res[5].value).toBeCloseTo(250 / res[4].value, 4);
  });

  it("computes bioethics sequential DP ceiling and Bayesian PPV/FDR and rejects non-integer queries or prior >= 1", () => {
    const res = calculate("bioethics-dp-fdr-budget");
    const epsTot = 0.35 * 4;
    const pMaxPct = (Math.exp(epsTot) / (1 + Math.exp(epsTot))) * 100;
    const ppvPct = ((0.15 * 0.8) / (0.15 * 0.8 + 0.85 * 0.05)) * 100;
    expect(res[0].value).toBeCloseTo(epsTot, 6);
    expect(res[1].value).toBeCloseTo(pMaxPct, 4);
    expect(res[2].value).toBeCloseTo(ppvPct, 4);
    expect(res[3].value).toBeCloseTo(100 - ppvPct, 4);
    expect(studyToolsForCourse("bioethics").map((tool) => tool.id)).toContain(
      "bioethics-dp-fdr-budget",
    );
    expect(() =>
      calculate("bioethics-dp-fdr-budget", { queries: "2.5" }),
    ).toThrow(/integer/);
    expect(() => calculate("bioethics-dp-fdr-budget", { prior: "1" })).toThrow(
      /strictly less than 1/,
    );
  });

  it("computes biosafety room ACH clearance times and Bigelow D-value log reduction", () => {
    const res = calculate("biosafety-ach-bigelow-clearance");
    expect(res[0].value).toBeCloseTo(100 * Math.exp(-4), 4);
    expect(res[1].value).toBeCloseTo((60 * Math.log(100)) / 12, 4);
    expect(res[2].value).toBeCloseTo((60 * Math.log(1000)) / 12, 4);
    expect(res[3].value).toBeCloseTo(15 / 1.8, 4);
    expect(res[4].value).toBeCloseTo(6 - 15 / 1.8, 4);
    expect(
      studyToolsForCourse("lab-biosafety").map((tool) => tool.id),
    ).toContain("biosafety-ach-bigelow-clearance");
  });
});

describe("radiation detection and measurement study tools", () => {
  it("integrates Bateman parent/daughter activities and detector counts", () => {
    const res = calculate("bateman-decay-counting");
    expect(res[2].value).toBeCloseTo(840.8964, 3);
    expect(res[3].value).toBeCloseTo(584.8116, 3);
    expect(res[4].value).toBeCloseTo(1425.708, 3);
    expect(res[5].value).toBeCloseTo(214327.85, 1);
    expect(
      calculate("bateman-decay-counting", { daughterHalfLife: "12" })[5].value,
    ).toBeGreaterThan(0);
  });

  it("solves the one-group inhour period and prompt jump below prompt critical", () => {
    const res = calculate("one-group-inhour-prompt-jump");
    expect(res[0].value).toBeCloseTo(0.230769, 5);
    expect(res[1].value).toBeCloseTo(1.3, 5);
    expect(res[2].value).toBeCloseTo(0.0239502, 6);
    expect(res[3].value).toBeCloseTo(41.7533, 3);
    expect(res[4].value).toBeCloseTo(500, 4);
    expect(() =>
      calculate("one-group-inhour-prompt-jump", { rhoPcm: "700" }),
    ).toThrow(/sub-prompt/);
  });

  it("computes net counting statistics, paired-time Currie limits and MDA", () => {
    const res = calculate("counting-statistics-mda");
    expect(res[0].value).toBeCloseTo(2.0, 8);
    expect(res[1].value).toBeCloseTo(0.0816497, 7);
    expect(res[2].value).toBeCloseTo(24.4949, 4);
    expect(res[3].value).toBeCloseTo(600, 8);
    expect(res[4].value).toBeCloseTo(1200, 8);
    expect(res[5].value).toBeCloseTo(56.9845, 3);
    expect(res[6].value).toBeCloseTo(116.6789, 3);
    expect(res[7].value).toBeCloseTo(0.915129, 5);
    expect(res[8].value).toBe(1);
  });

  it("applies dead time separately to gross and background rates", () => {
    const res = calculate("counting-statistics-mda", { deadTimeUs: "100" });
    expect(res[0].value).toBeCloseTo(2.00080026, 7);
    expect(res[3].value).toBeCloseTo(600.060006, 5);
    expect(res[4].value).toBeCloseTo(1200.120012, 5);
    expect(res[7].value).toBeCloseTo(0.9151737, 6);
    expect(() =>
      calculate("counting-statistics-mda", { deadTimeUs: "400000" }),
    ).toThrow(/dead-time product/);
  });

  it("keeps the Bateman near-equal-rate limit continuous across the old 1e-12 threshold", () => {
    const epsBelow = 0.5e-12;
    const epsAbove = 2e-12;
    const below = calculate("bateman-decay-counting", {
      parentHalfLife: "10",
      daughterHalfLife: `${10 / (1 + epsBelow)}`,
    });
    const above = calculate("bateman-decay-counting", {
      parentHalfLife: "10",
      daughterHalfLife: `${10 / (1 + epsAbove)}`,
    });
    expect(below[5].value).toBeGreaterThan(0);
    expect(above[5].value).toBeGreaterThan(0);
    expect(
      Math.abs(above[5].value - below[5].value) / below[5].value,
    ).toBeLessThan(1e-5);
  });

  it("evaluates quality-dependent uniform and Tong-corrected DNBR margins", () => {
    const res = calculate("dnbr-quality-margin");
    expect(res[0].value).toBeCloseTo(0.0882609, 6);
    expect(res[1].value).toBeCloseTo(2.18694, 4);
    expect(res[2].value).toBeCloseTo(1.91837, 4);
    expect(res[3].value).toBeCloseTo(1.65677, 4);
    expect(res[4].value).toBeCloseTo(1.45331, 4);
    expect(res[5].value).toBeCloseTo(1.37026, 4);
    expect(res[6].value).toBeCloseTo(3.80777, 3);
    expect(() =>
      calculate("dnbr-quality-margin", { cx: "5", qualityIn: "0.4" }),
    ).toThrow(/Quality factor/);
  });

  it("computes closed-loop natural-circulation flow, buoyancy and subcooling margin", () => {
    const res = calculate("natural-circulation-margin");
    expect(res[0].value).toBeCloseTo(49.1645, 3);
    expect(res[1].value).toBeCloseTo(45.1998, 3);
    expect(res[2].value).toBeCloseTo(3.87363, 4);
    expect(res[3].value).toBeCloseTo(295.1998, 3);
    expect(res[4].value).toBeCloseTo(34.8002, 3);
    expect(res[5].value).toBeCloseTo(23.5467, 3);
    expect(res[6].value).toBeCloseTo(2.35467, 4);
    expect(() =>
      calculate("natural-circulation-margin", { tSat: "200" }),
    ).toThrow(/Saturation temperature/);
  });
});

describe("Wave 13 domain-native study tools", () => {
  it("reaches 91 tools with expected category counts", () => {
    expect(studyTools).toHaveLength(91);
    const counts = Object.fromEntries(
      studyToolCategories.map((cat) => [
        cat.id,
        studyTools.filter((tool) => tool.category === cat.id).length,
      ]),
    );
    expect(counts).toEqual({
      foundational: 24,
      regenerative: 22,
      "autonomous-labs": 17,
      "facilities-nuclear": 28,
    });
  });

  it("computes qPCR amplification efficiency, copy number, fold-change, and guards overflow", () => {
    const res = calculate("qpcr-amplification-efficiency");
    const amp = 10 ** (1 / 3.32);
    expect(res[0].value).toBeCloseTo((amp - 1) * 100, 4);
    expect(res[1].value).toBeCloseTo(amp - 1, 6);
    expect(res[2].value).toBeCloseTo(amp, 6);
    expect(res[3].value).toBeCloseTo(1000 * amp ** 20, 0);
    expect(res[4].value).toBeCloseTo(3 + 20 / 3.32, 6);
    expect(res[5].value).toBeCloseTo(amp ** 2, 6);

    const exact100 = calculate("qpcr-amplification-efficiency", {
      slope: String(-1 / Math.log10(2)),
    });
    expect(exact100[0].value).toBeCloseTo(100, 6);
    expect(exact100[5].value).toBeCloseTo(4, 6);

    expect(() =>
      calculate("qpcr-amplification-efficiency", { slope: "-2.0" }),
    ).toThrow(/at most -2.5/);
    expect(() =>
      calculate("qpcr-amplification-efficiency", { slope: "-5.0" }),
    ).toThrow(/at least -4.5/);
    expect(() =>
      calculate("qpcr-amplification-efficiency", {
        initialCopies: "1e305",
        ct: "20",
      }),
    ).toThrow(/numeric range/);
    expect(studyToolsForCourse("molecular-biology").map((t) => t.id)).toContain(
      "qpcr-amplification-efficiency",
    );
  });

  it("computes synthetic viral-vector Poisson occupancy, zero-MOI boundary, and integer k validation", () => {
    const tool = studyTools.find(
      (item) => item.id === "viral-vector-moi-poisson",
    )!;
    expect(tool.assumptions.toLowerCase()).toContain("non-clinical");
    expect(tool.assumptions.toLowerCase()).toContain("synthetic");

    const res = calculate("viral-vector-moi-poisson");
    const eNeg = Math.exp(-1.5);
    expect(res[0].value).toBeCloseTo(eNeg * 100, 5);
    expect(res[1].value).toBeCloseTo((1 - eNeg) * 100, 5);
    expect(res[2].value).toBeCloseTo(1.5 * eNeg * 100, 5);
    expect(res[3].value).toBeCloseTo((1 - 2.5 * eNeg) * 100, 5);
    expect(res[4].value).toBeCloseTo(1.5 * eNeg * 100, 5);
    expect(res[5].value).toBeCloseTo(1e6 * (1 - eNeg), 1);

    const k3 = calculate("viral-vector-moi-poisson", { targetK: "3" });
    expect(k3[4].value).toBeCloseTo(((1.5 ** 3 * eNeg) / 6) * 100, 5);

    const zeroMoi = calculate("viral-vector-moi-poisson", { moi: "0" });
    expect(zeroMoi[0].value).toBe(100);
    expect(zeroMoi[1].value).toBe(0);
    expect(zeroMoi[3].value).toBe(0);
    expect(zeroMoi[4].value).toBe(0);

    expect(() =>
      calculate("viral-vector-moi-poisson", { targetK: "2.5" }),
    ).toThrow(/integer/);
    expect(studyToolsForCourse("gene-therapy").map((t) => t.id)).toContain(
      "viral-vector-moi-poisson",
    );
  });

  it("computes synthetic two-compartment PK exposure, terminal half-life, and PEG Flory brush ratio", () => {
    const tool = studyTools.find(
      (item) => item.id === "nanocarrier-two-compartment-pk",
    )!;
    expect(tool.assumptions.toLowerCase()).toContain("synthetic");
    expect(tool.assumptions.toLowerCase()).toContain("not clinical");

    const res = calculate("nanocarrier-two-compartment-pk");
    expect(res[0].value).toBeCloseTo(
      60 * Math.exp(-4.8) + 40 * Math.exp(-0.6),
      5,
    );
    expect(res[1].value).toBeCloseTo(60 / 1.2 + 40 / 0.15, 5);
    expect(res[2].value).toBeCloseTo(Math.LN2 / 0.15, 5);
    expect(res[3].value).toBeCloseTo(0.35 * 45 ** 0.6, 5);
    expect(res[4].value).toBeCloseTo((0.35 * 45 ** 0.6) / 2.0, 5);
    expect(res[4].value).toBeGreaterThan(1);

    const mushroom = calculate("nanocarrier-two-compartment-pk", {
      timeH: "0",
      graftSpacing: "5",
    });
    expect(mushroom[0].value).toBeCloseTo(100, 6);
    expect(mushroom[4].value).toBeLessThan(1);
    expect(studyToolsForCourse("nanomedicine").map((t) => t.id)).toContain(
      "nanocarrier-two-compartment-pk",
    );
  });

  it("computes planar 2-link forward kinematics, Jacobian determinant, singularities, and static torques", () => {
    const res = calculate("planar-2link-kinematics-jacobian");
    const expectedX = 0.4 * Math.cos(Math.PI / 6);
    expect(res[0].value).toBeCloseTo(expectedX, 6);
    expect(res[1].value).toBeCloseTo(0.5, 6);
    expect(res[2].value).toBeCloseTo(Math.hypot(expectedX, 0.5), 6);
    expect(res[3].value).toBeCloseTo(0.4 * 0.3 * Math.sin(Math.PI / 3), 6);
    expect(res[4].value).toBeCloseTo(expectedX * -10, 6);
    expect(res[5].value).toBe(0);

    const singular = calculate("planar-2link-kinematics-jacobian", {
      theta2Deg: "0",
    });
    expect(singular[3].value).toBe(0);
    expect(singular[2].value).toBeCloseTo(0.7, 6);

    const folded = calculate("planar-2link-kinematics-jacobian", {
      theta2Deg: "180",
    });
    expect(folded[3].value).toBe(0);
    expect(folded[2].value).toBeCloseTo(0.1, 6);

    const horizForce = calculate("planar-2link-kinematics-jacobian", {
      fx: "10",
      fy: "0",
    });
    expect(horizForce[4].value).toBeCloseTo(-5, 6);
    expect(horizForce[5].value).toBeCloseTo(-3, 6);
    expect(
      studyToolsForCourse("autonomous-labs-automation").map((t) => t.id),
    ).toContain("planar-2link-kinematics-jacobian");
  });

  it("computes Amdahl speedup, two-level cache AMAT, and roofline ridge-point saturation", () => {
    const res = calculate("cache-amat-amdahl-roofline");
    expect(res[0].value).toBeCloseTo(1 / (0.15 + 0.85 / 8), 6);
    expect(res[1].value).toBeCloseTo(2.3, 6);
    expect(res[2].value).toBeCloseTo(5.0, 6);
    expect(res[3].value).toBeCloseTo(100, 6);
    expect(res[4].value).toBeCloseTo(50, 6);

    const computeBound = calculate("cache-amat-amdahl-roofline", {
      intensity: "10",
      parallelFrac: "0",
    });
    expect(computeBound[0].value).toBe(1);
    expect(computeBound[3].value).toBe(200);
    expect(computeBound[4].value).toBe(100);
    expect(
      studyToolsForCourse("computer-architecture-embedded-systems").map(
        (t) => t.id,
      ),
    ).toContain("cache-amat-amdahl-roofline");
  });

  it("computes Biot lumped decay, validity flag, LMTD (including ΔT1 = ΔT2), and exchanger heat duty", () => {
    const tool = studyTools.find(
      (item) => item.id === "lumped-biot-heat-exchanger",
    )!;
    expect(tool.assumptions).toContain("Bi < 0.1");

    const res = calculate("lumped-biot-heat-exchanger");
    const bi = (50 * 0.01) / 15;
    const dtLm = (40 - 15) / Math.log(40 / 15);
    expect(res[0].value).toBeCloseTo(bi, 6);
    expect(res[1].value).toBe(1);
    expect(res[2].value).toBeCloseTo(Math.exp(-bi * 2), 6);
    expect(res[3].value).toBeCloseTo(dtLm, 5);
    expect(res[4].value).toBeCloseTo(400 * 2 * dtLm, 3);
    expect(res[5].value).toBeCloseTo((400 * 2 * dtLm) / 1000, 5);

    const equalDt = calculate("lumped-biot-heat-exchanger", {
      dt1: "25",
      dt2: "25",
      h: "500",
    });
    expect(equalDt[1].value).toBe(0);
    expect(equalDt[3].value).toBe(25);
    expect(equalDt[4].value).toBe(20000);
    expect(
      studyToolsForCourse("heat-mass-transfer").map((t) => t.id),
    ).toContain("lumped-biot-heat-exchanger");
  });

  it("computes Euler column buckling load, stress, slenderness, and governing ideal yield-vs-buckling capacity", () => {
    const tool = studyTools.find(
      (item) => item.id === "euler-buckling-column-capacity",
    )!;
    expect(tool.assumptions.toLowerCase()).toContain("non-operational");
    expect(tool.assumptions).toContain("PE stamp");

    const res = calculate("euler-buckling-column-capacity");
    const rg = Math.sqrt(2e-6 / 0.002);
    const pCrKn = (Math.PI ** 2 * 200e9 * 2e-6) / 9 / 1e3;
    expect(res[0].value).toBeCloseTo(rg, 6);
    expect(res[1].value).toBeCloseTo(3 / rg, 5);
    expect(res[2].value).toBeCloseTo(pCrKn, 4);
    expect(res[3].value).toBeCloseTo((pCrKn * 1e3) / 0.002 / 1e6, 4);
    expect(res[4].value).toBeCloseTo(500, 6);
    expect(res[5].value).toBeCloseTo(pCrKn, 4);

    const stubby = calculate("euler-buckling-column-capacity", {
      lengthM: "1.0",
    });
    expect(stubby[2].value).toBeGreaterThan(stubby[4].value);
    expect(stubby[5].value).toBeCloseTo(500, 6);
    expect(
      studyToolsForCourse("construction-engineering").map((t) => t.id),
    ).toContain("euler-buckling-column-capacity");
  });

  it("computes 1D quantum well energies and canonical 2-level Boltzmann/Schottky thermodynamics", () => {
    const res = calculate("boltzmann-partition-quantum-well");
    const e1 =
      6.62607015e-34 ** 2 / (8 * 9.1093837015e-31 * 1e-18) / 1.602176634e-19;
    const kbEv = 1.380649e-23 / 1.602176634e-19;
    const x = 0.05 / (kbEv * 300);
    const z = 1 + 2 * Math.exp(-x);
    const p1 = (2 * Math.exp(-x)) / z;
    expect(res[0].value).toBeCloseTo(e1, 5);
    expect(res[1].value).toBeCloseTo(4 * e1, 5);
    expect(res[2].value).toBeCloseTo(x, 5);
    expect(res[3].value).toBeCloseTo(z, 6);
    expect(res[4].value).toBeCloseTo(p1, 6);
    expect(res[5].value).toBeCloseTo(x * x * p1 * (1 - p1), 6);

    const cryogenic = calculate("boltzmann-partition-quantum-well", {
      temperatureK: "0.01",
    });
    expect(cryogenic[4].value).toBe(0);
    expect(cryogenic[5].value).toBe(0);

    expect(() =>
      calculate("boltzmann-partition-quantum-well", { quantumN: "1.5" }),
    ).toThrow(/integer/);
    expect(
      studyToolsForCourse("statistical-quantum-physics").map((t) => t.id),
    ).toContain("boltzmann-partition-quantum-well");
  });
});

describe("Wave 14 nuclear integration study tools", () => {
  it("links all four new tools to the capstone course", () => {
    expect(
      studyToolsForCourse("nuclear-systems-integration-capstone").map(
        (tool) => tool.id,
      ),
    ).toEqual([
      "decay-heat-shutdown-budget",
      "activation-saturation-activity",
      "fuel-pin-radial-conduction",
      "multilayer-shield-transmission",
    ]);
  });

  it("computes single-exponential decay-heat power, energy budget and threshold time", () => {
    const res = calculate("decay-heat-shutdown-budget");
    const initial = 3000 * 0.065;
    const expo = Math.exp(-1 / 2.5);
    expect(res[0].value).toBeCloseTo(initial, 6);
    expect(res[1].value).toBeCloseTo(initial * expo, 6);
    expect(res[2].value).toBeCloseTo(100 * expo, 6);
    expect(res[3].value).toBeCloseTo(initial * 2.5 * (1 - expo), 6);
    expect(res[4].value).toBeCloseTo(initial * 2.5 * expo, 6);
    expect(res[5].value).toBeCloseTo(2.5 * Math.log(initial / 10), 6);
    expect(() =>
      calculate("decay-heat-shutdown-budget", { thresholdMw: "195" }),
    ).toThrow(/below decay power/);
  });

  it("computes activation saturation, end-of-irradiation activity and cooled activity", () => {
    const res = calculate("activation-saturation-activity");
    const lambda = Math.LN2 / 2.7;
    const sat = 10;
    const frac = 1 - Math.exp(-lambda * 2);
    expect(res[0].value).toBeCloseTo(sat, 6);
    expect(res[1].value).toBeCloseTo(sat, 6);
    expect(res[2].value).toBeCloseTo(100 * frac, 6);
    expect(res[3].value).toBeCloseTo(sat * frac, 6);
    expect(res[4].value).toBeCloseTo(Math.exp(-lambda), 6);
    expect(res[5].value).toBeCloseTo(sat * frac * Math.exp(-lambda), 6);
    expect(() =>
      calculate("activation-saturation-activity", {
        flux: "1e308",
        targetAtomsE24: "1e308",
      }),
    ).toThrow(/numeric range/);
  });

  it("computes cylindrical fuel-pin temperature rise, surface flux and screening margin", () => {
    const res = calculate("fuel-pin-radial-conduction");
    const r = 0.0045;
    const qp = 18000;
    const dT = qp / (4 * Math.PI * 3);
    expect(res[0].value).toBeCloseTo(qp / (Math.PI * r * r) / 1e6, 6);
    expect(res[1].value).toBeCloseTo(dT, 6);
    expect(res[2].value).toBeCloseTo(400 + dT, 6);
    expect(res[3].value).toBeCloseTo(400 + 0.75 * dT, 6);
    expect(res[4].value).toBeCloseTo(qp / (2 * Math.PI * r) / 1e6, 6);
    expect(res[5].value).toBeCloseTo(1200 - (400 + dT), 6);
    expect(() =>
      calculate("fuel-pin-radial-conduction", { conductivity: "0" }),
    ).toThrow(/greater than 0/);
  });

  it("computes three-layer optical depth, transmission, buildup and exit rate", () => {
    const res = calculate("multilayer-shield-transmission");
    const tau = 0.15 * 2 + 0.3 * 2 + 0.08 * 4;
    const adjusted = 1.2 * Math.exp(-tau);
    expect(res[0].value).toBeCloseTo(8, 6);
    expect(res[1].value).toBeCloseTo(tau, 6);
    expect(res[2].value).toBeCloseTo(Math.exp(-tau), 6);
    expect(res[3].value).toBeCloseTo(adjusted, 6);
    expect(res[4].value).toBeCloseTo(1000 * adjusted, 6);
    expect(res[5].value).toBeCloseTo(1 / adjusted, 6);
    expect(() =>
      calculate("multilayer-shield-transmission", {
        mu1: "1000",
        mu2: "1000",
        mu3: "1000",
        thickness1: "100",
        thickness2: "100",
        thickness3: "100",
      }),
    ).toThrow(/optical depth/);
  });

  it("handles transparent layers, zero optical depth and double-precision underflow", () => {
    const transparent = calculate("multilayer-shield-transmission", {
      mu1: "0",
      mu2: "0",
      mu3: "0",
      buildup: "1",
    });
    expect(transparent[1].value).toBe(0);
    expect(transparent[2].value).toBe(1);
    expect(transparent[3].value).toBe(1);
    expect(transparent[4].value).toBe(1000);
    expect(transparent[5].value).toBe(1);

    const oneTransparent = calculate("multilayer-shield-transmission", {
      mu1: "0",
    });
    const expectedTau = 0.3 * 2 + 0.08 * 4;
    expect(oneTransparent[1].value).toBeCloseTo(expectedTau, 12);
    expect(oneTransparent[1].value).toBeLessThan(0.15 * 2 + expectedTau);

    const zeroThickness = {
      thickness1: "0",
      thickness2: "0",
      thickness3: "0",
      buildup: "1",
    };
    const identity = calculate("multilayer-shield-transmission", zeroThickness);
    expect(identity[0].value).toBe(0);
    expect(identity[1].value).toBe(0);
    expect(identity[2].value).toBe(1);
    expect(identity[3].value).toBe(1);
    expect(identity[4].value).toBe(1000);
    for (const input of [
      zeroThickness,
      { mu1: "0", mu2: "0", mu3: "0", buildup: "1.2" },
    ]) {
      expect(() =>
        calculate("multilayer-shield-transmission", {
          ...input,
          buildup: "1.2",
        }),
      ).toThrow(/zero total optical depth/);
    }
    expect(() =>
      calculate("multilayer-shield-transmission", {
        mu1: "1000",
        mu2: "1000",
        mu3: "1000",
        thickness1: "100",
        thickness2: "100",
        thickness3: "100",
      }),
    ).toThrow(/underflows to zero in double precision/);
  });
});

describe("Wave 15C-1 new course study tools", () => {
  const wave15Ids: StudyToolId[] = [
    "optics-abbe-gaussian-snr",
    "microfluidic-poiseuille-peclet",
    "bioinformatics-fba-hill-fdr",
    "bayes-opt-gp-acquisition",
  ];

  it("renders valid strict KaTeX equationTex for all 91 tools and avoids raw E-notation in Wave 15C-1 copy", () => {
    expect(studyTools).toHaveLength(91);
    for (const tool of studyTools) {
      expect(tool.equationTex.trim().length).toBeGreaterThan(0);
      const html = katex.renderToString(tool.equationTex, {
        displayMode: true,
        throwOnError: true,
        strict: "error",
      });
      expect(html).toContain("katex");
      expect(html).not.toContain("katex-error");
    }

    const rawENotation = /\b\d+(?:\.\d+)?e[+-]?\d+\b/i;
    for (const id of wave15Ids) {
      const tool = studyTools.find((item) => item.id === id)!;
      expect(tool.assumptions.toLowerCase()).toContain("synthetic");
      expect(tool.assumptions.toLowerCase()).toContain("non-operational");
      expect(tool.assumptions.toLowerCase()).toContain("limitations");
      for (const text of [
        tool.title,
        tool.description,
        tool.equation,
        tool.assumptions,
        ...tool.fields.map((field) => field.label),
      ]) {
        expect(text).not.toMatch(rawENotation);
      }
      for (const row of calculate(id)) {
        expect(row.label).not.toMatch(rawENotation);
        expect(row.unit).not.toMatch(rawENotation);
      }
    }
  });

  it("computes Abbe/Rayleigh/axial resolution, thin-lens imaging, and fluorescence SNR", () => {
    const res = calculate("optics-abbe-gaussian-snr");
    expect(res[0].value).toBeCloseTo(520 / (2 * 1.2), 6);
    expect(res[1].value).toBeCloseTo((0.61 * 520) / 1.2, 6);
    expect(res[2].value).toBeCloseTo((2 * 1.33 * 520) / (1.2 * 1.2), 6);
    expect(res[3].value).toBeCloseTo(150, 6);
    expect(res[4].value).toBeCloseTo(-2, 6);
    expect(res[5].value).toBeCloseTo(400 / Math.sqrt(400 + 40 + 9), 6);

    const virtualImg = calculate("optics-abbe-gaussian-snr", {
      objectDistMm: "25",
    });
    expect(virtualImg[3].value).toBeCloseTo(-50, 6);
    expect(virtualImg[4].value).toBeCloseTo(2, 6);

    const zeroSignal = calculate("optics-abbe-gaussian-snr", {
      signalPhotons: "0",
    });
    expect(zeroSignal[5].value).toBe(0);

    expect(() =>
      calculate("optics-abbe-gaussian-snr", {
        na: "1.4",
        refractiveIndex: "1.33",
      }),
    ).toThrow(/cannot exceed the immersion refractive index/);
    expect(() =>
      calculate("optics-abbe-gaussian-snr", { objectDistMm: "50" }),
    ).toThrow(/image forms at infinity/);
    expect(() =>
      calculate("optics-abbe-gaussian-snr", {
        signalPhotons: "0",
        backgroundPhotons: "0",
        readNoiseE: "0",
      }),
    ).toThrow(/noise floor is non-zero/);
    expect(() =>
      calculate("optics-abbe-gaussian-snr", { refractiveIndex: "0.9" }),
    ).toThrow(/at least 1/);
    expect(
      studyToolsForCourse("optics-photonics-microscopy").map((t) => t.id),
    ).toEqual([
      "optics-abbe-gaussian-snr",
      "semiconductor-pn-mosfet-lithography",
      "vision-stereo-depth-ransac",
      "imaging-ct-mri-ultrasound-snr",
      "flow-cytometry-compensation-poisson",
    ]);
  });

  it("computes microchannel Hagen–Poiseuille resistance, h⁻³ scaling, shear, Re, Pe, and Lmix", () => {
    const res = calculate("microfluidic-poiseuille-peclet");
    expect(res[0].value).toBeCloseTo(9.6, 6);
    expect(res[0].unit).toBe("kPa·s/μL");
    expect(res[1].value).toBeCloseTo(1.6, 6);
    expect(res[2].value).toBeCloseTo(50 / 3, 6);
    expect(res[3].value).toBeCloseTo(2.0, 6);
    expect(res[4].value).toBeCloseTo(4 / 3, 6);
    expect(res[5].value).toBeCloseTo(20000 / 3, 4);
    expect(res[6].value).toBeCloseTo(4000 / 3, 4);

    const halfHeight = calculate("microfluidic-poiseuille-peclet", {
      heightUm: "25",
    });
    expect(halfHeight[0].value).toBeCloseTo(res[0].value * 8, 6);
    expect(halfHeight[1].value).toBeCloseTo(res[1].value * 8, 6);
    expect(halfHeight[2].value).toBeCloseTo(res[2].value * 2, 6);
    expect(halfHeight[3].value).toBeCloseTo(res[3].value * 4, 6);

    expect(() =>
      calculate("microfluidic-poiseuille-peclet", { heightUm: "0" }),
    ).toThrow(/greater than 0/);
    expect(() =>
      calculate("microfluidic-poiseuille-peclet", { flowRateUlMin: "-1" }),
    ).toThrow(/greater than 0/);
    expect(() =>
      calculate("microfluidic-poiseuille-peclet", { diffusivityUm2S: "0" }),
    ).toThrow(/greater than 0/);
    expect(
      studyToolsForCourse("microfluidics-lab-on-a-chip").map((t) => t.id),
    ).toEqual(["microfluidic-poiseuille-peclet"]);
  });

  it("computes Hill switch occupancy, sensitivity, Karlin–Altschul E-value, and BH threshold", () => {
    const res = calculate("bioinformatics-fba-hill-fdr");
    const theta = 1.2 ** 3 / (1 + 1.2 ** 3);
    expect(res[0].value).toBeCloseTo(theta * 100, 6);
    expect(res[1].value).toBeCloseTo(100 * theta, 6);
    expect(res[2].value).toBeCloseTo(3 * (1 - theta), 6);
    expect(res[3].value).toBeCloseTo(Math.log2(81) / 3, 6);
    expect(res[4].value).toBeCloseTo(100e6 * 2 ** -36, 12);
    expect(res[5].value).toBeCloseTo(0.00125, 8);

    const zeroAct = calculate("bioinformatics-fba-hill-fdr", {
      activatorNm: "0",
    });
    expect(zeroAct[0].value).toBe(0);
    expect(zeroAct[1].value).toBe(0);
    expect(zeroAct[2].value).toBeCloseTo(3, 6);

    const halfAct = calculate("bioinformatics-fba-hill-fdr", {
      activatorNm: "50",
    });
    expect(halfAct[0].value).toBeCloseTo(50, 6);
    expect(halfAct[2].value).toBeCloseTo(1.5, 6);

    const saturated = calculate("bioinformatics-fba-hill-fdr", {
      activatorNm: "1e100",
      hillN: "20",
    });
    expect(saturated[0].value).toBeCloseTo(100, 6);

    expect(() =>
      calculate("bioinformatics-fba-hill-fdr", { rankK: "2.5" }),
    ).toThrow(/integer/);
    expect(() =>
      calculate("bioinformatics-fba-hill-fdr", { totalHypothesesM: "10.5" }),
    ).toThrow(/integer/);
    expect(() =>
      calculate("bioinformatics-fba-hill-fdr", {
        rankK: "1001",
        totalHypothesesM: "1000",
      }),
    ).toThrow(/cannot exceed total hypotheses/);
    expect(() =>
      calculate("bioinformatics-fba-hill-fdr", { bitScore: "950" }),
    ).toThrow(/at most 900/);
    expect(() =>
      calculate("bioinformatics-fba-hill-fdr", {
        searchSpaceM: "1e-100",
        bitScore: "900",
      }),
    ).toThrow(/underflows to zero/);
    expect(
      studyToolsForCourse("computational-biology-bioinformatics").map(
        (t) => t.id,
      ),
    ).toContain("bioinformatics-fba-hill-fdr");
  });

  it("computes Bayesian UCB, standardized improvement, F1, Dice-from-IoU, and ridge shrinkage", () => {
    const res = calculate("bayes-opt-gp-acquisition");
    expect(res[0].value).toBeCloseTo(1.02, 6);
    expect(res[1].value).toBeCloseTo(0.5, 6);
    expect(res[2].value).toBeCloseTo((2 * 0.85 * 0.75) / (0.85 + 0.75), 6);
    expect(res[3].value).toBeCloseTo((2 * 0.65) / 1.65, 6);
    expect(res[4].value).toBeCloseTo(0.8, 6);

    const boundaries = calculate("bayes-opt-gp-acquisition", {
      gpMean: "-0.5",
      fBest: "-0.2",
      kappa: "0",
      precision: "0",
      recall: "0",
      iou: "1",
      lambdaRatio: "0",
    });
    expect(boundaries[0].value).toBeCloseTo(-0.5, 6);
    expect(boundaries[1].value).toBeCloseTo(-2.5, 6);
    expect(boundaries[2].value).toBe(0);
    expect(boundaries[3].value).toBe(1);
    expect(boundaries[4].value).toBe(1);

    expect(() => calculate("bayes-opt-gp-acquisition", { gpStd: "0" })).toThrow(
      /greater than 0/,
    );
    expect(() =>
      calculate("bayes-opt-gp-acquisition", { kappa: "-0.1" }),
    ).toThrow(/at least 0/);
    expect(() =>
      calculate("bayes-opt-gp-acquisition", { precision: "1.1" }),
    ).toThrow(/at most 1/);
    expect(() =>
      calculate("bayes-opt-gp-acquisition", { iou: "-0.05" }),
    ).toThrow(/at least 0/);
    expect(
      studyToolsForCourse("machine-learning-autonomous-science").map(
        (t) => t.id,
      ),
    ).toEqual(["bayes-opt-gp-acquisition", "vision-stereo-depth-ransac"]);
  });
});

describe("Wave 16C-1 new course study tools", () => {
  const wave16Ids: StudyToolId[] = [
    "electrochem-nernst-butler-volmer",
    "manufacturing-taylor-mrr-abbe",
    "synbio-rbs-toggle-burden",
    "hvac-cleanroom-ach-psychrometrics",
  ];

  it("renders strict KaTeX equationTex for all 91 tools, matches studyToolCatalog parity, uses camelCase field IDs, and enforces synthetic/limitations copy without raw E-notation", () => {
    expect(studyTools).toHaveLength(91);
    expect(studyToolCatalog).toHaveLength(91);
    expect(
      studyTools.map(
        ({ id, category, chunk, title, description, courseIds }) => ({
          id,
          category,
          chunk,
          title,
          description,
          courseIds,
        }),
      ),
    ).toEqual(studyToolCatalog);
    for (const tool of studyTools) {
      for (const field of tool.fields) {
        expect(field.id).not.toContain("_");
      }
    }
    const hvacTool = studyTools.find(
      (item) => item.id === "hvac-cleanroom-ach-psychrometrics",
    )!;
    expect(hvacTool.equationTex).toContain("100\\,\\exp");
    const rawENotation = /\b\d+(?:\.\d+)?e[+-]?\d+\b/i;
    for (const id of wave16Ids) {
      const tool = studyTools.find((item) => item.id === id)!;
      const html = katex.renderToString(tool.equationTex, {
        displayMode: true,
        throwOnError: true,
        strict: "error",
      });
      expect(html).toContain("katex");
      expect(html).not.toContain("katex-error");
      expect(tool.assumptions.toLowerCase()).toContain("synthetic");
      expect(tool.assumptions.toLowerCase()).toContain("non-operational");
      expect(tool.assumptions.toLowerCase()).toContain("limitations");
      for (const text of [
        tool.title,
        tool.description,
        tool.equation,
        tool.assumptions,
        ...tool.fields.map((field) => field.label),
      ]) {
        expect(text).not.toMatch(rawENotation);
      }
      for (const row of calculate(id)) {
        expect(row.label).not.toMatch(rawENotation);
        expect(row.unit).not.toMatch(rawENotation);
      }
    }
  });

  it("computes Nernst OCV, linearized Butler–Volmer polarization, power, round-trip efficiency, and ohmic heating", () => {
    const res = calculate("electrochem-nernst-butler-volmer");
    const expectedEoc =
      3.7 - ((8.314462618 * 298.15) / 96485.33212) * Math.log(2);
    const expectedEta = 2.0 * (0.25 + 0.15);
    const expectedVd = expectedEoc - expectedEta;
    expect(res[0].value).toBeCloseTo(expectedEoc, 6);
    expect(res[1].value).toBeCloseTo(expectedEta, 6);
    expect(res[2].value).toBeCloseTo(expectedVd, 6);
    expect(res[3].value).toBeCloseTo(expectedVd * 2.0, 6);
    expect(res[4].value).toBeCloseTo(99 * (expectedVd / 4.1), 5);
    expect(res[5].value).toBeCloseTo(1.0, 6);

    const openCircuit = calculate("electrochem-nernst-butler-volmer", {
      I: "0",
      qRxn: "1",
    });
    expect(openCircuit[0].value).toBeCloseTo(3.7, 6);
    expect(openCircuit[1].value).toBe(0);
    expect(openCircuit[2].value).toBeCloseTo(3.7, 6);
    expect(openCircuit[3].value).toBe(0);
    expect(openCircuit[5].value).toBe(0);

    expect(() =>
      calculate("electrochem-nernst-butler-volmer", { n: "1.5" }),
    ).toThrow(/integer/);
    expect(() =>
      calculate("electrochem-nernst-butler-volmer", { I: "20" }),
    ).toThrow(/short-circuit/);
    expect(() =>
      calculate("electrochem-nernst-butler-volmer", { vC: "3.2" }),
    ).toThrow(/V_c must be at least/);
    expect(() =>
      calculate("electrochem-nernst-butler-volmer", {
        E0: "0.01",
        qRxn: "1000",
      }),
    ).toThrow(/must be positive/);
    expect(
      studyToolsForCourse("electrochemistry-batteries-energy-storage").map(
        (t) => t.id,
      ),
    ).toEqual([
      "electrochem-nernst-butler-volmer",
      "pv-array-battery-autonomy",
    ]);
  });

  it("computes Taylor tool life, MRR, ideal roughness, Abbe offset error, thermal drift, and combined linear error", () => {
    const res = calculate("manufacturing-taylor-mrr-abbe");
    expect(res[0].value).toBeCloseTo(16, 6);
    expect(res[1].value).toBeCloseTo(8, 6);
    expect(res[2].value).toBeCloseTo(0.5625, 6);
    expect(res[3].value).toBeCloseTo(3.0, 6);
    expect(res[4].value).toBeCloseTo(2.808, 6);
    expect(res[5].value).toBeCloseTo(5.808, 6);

    const doubleSpeed = calculate("manufacturing-taylor-mrr-abbe", {
      V: "300",
    });
    expect(doubleSpeed[0].value).toBeCloseTo(1, 6);

    const zeroOffset = calculate("manufacturing-taylor-mrr-abbe", {
      lAbbe: "0",
    });
    expect(zeroOffset[3].value).toBe(0);
    expect(zeroOffset[4].value).toBe(0);
    expect(zeroOffset[5].value).toBe(0);

    expect(() =>
      calculate("manufacturing-taylor-mrr-abbe", { nTaylor: "1.2" }),
    ).toThrow(/at most 1/);
    expect(() =>
      calculate("manufacturing-taylor-mrr-abbe", { V: "0" }),
    ).toThrow(/greater than 0/);
    expect(() =>
      calculate("manufacturing-taylor-mrr-abbe", {
        V: "1",
        cTaylor: "1000",
        nTaylor: "0.001",
      }),
    ).toThrow(/numeric range/);
    expect(
      studyToolsForCourse(
        "precision-manufacturing-open-hardware-fabrication",
      ).map((t) => t.id),
    ).toEqual([
      "manufacturing-taylor-mrr-abbe",
      "servo-actuator-torque-inertia",
    ]);
  });

  it("computes leaky Hill repression, fold-change, and ribosomal-burden growth and output attenuation", () => {
    const res = calculate("synbio-rbs-toggle-burden");
    expect(res[0].value).toBeCloseTo(24.0, 6);
    expect(res[1].value).toBeCloseTo(100 / 24, 6);
    expect(res[2].value).toBeCloseTo(0.96, 6);
    expect(res[3].value).toBeCloseTo(19.2, 6);
    expect(res[4].value).toBeCloseTo(20.0, 6);

    const unrepressed = calculate("synbio-rbs-toggle-burden", {
      R: "0",
      bLoad: "0",
    });
    expect(unrepressed[0].value).toBeCloseTo(100, 6);
    expect(unrepressed[1].value).toBeCloseTo(1, 6);
    expect(unrepressed[2].value).toBeCloseTo(1.2, 6);
    expect(unrepressed[3].value).toBeCloseTo(100, 6);
    expect(unrepressed[4].value).toBe(0);

    const saturatedLeaky = calculate("synbio-rbs-toggle-burden", {
      R: "1e100",
      n: "20",
    });
    expect(saturatedLeaky[0].value).toBeCloseTo(5.0, 6);
    expect(saturatedLeaky[1].value).toBeCloseTo(20.0, 6);

    expect(() =>
      calculate("synbio-rbs-toggle-burden", {
        R: "1e100",
        n: "20",
        fLeak: "0",
      }),
    ).toThrow(/numeric range/);
    expect(() =>
      calculate("synbio-rbs-toggle-burden", { fLeak: "1.1" }),
    ).toThrow(/at most 1/);
    expect(
      studyToolsForCourse("synthetic-biology-genetic-circuits").map(
        (t) => t.id,
      ),
    ).toEqual(["synbio-rbs-toggle-burden", "protein-folding-spr-library"]);
    expect(
      studyToolsForCourse("computational-biology-bioinformatics").map(
        (t) => t.id,
      ),
    ).toEqual([
      "bioinformatics-fba-hill-fdr",
      "synbio-rbs-toggle-burden",
      "epigenetics-methylation-gompertz-clock",
    ]);
  });

  it("computes cleanroom HEPA decay rate, remaining particle fraction, t_99, envelope load, and ERV sensible savings", () => {
    const res = calculate("hvac-cleanroom-ach-psychrometrics");
    const kEff = 20 * 0.9997;
    const remPct = 100 * Math.exp((-kEff * 10) / 60);
    const t99 = (60 * Math.log(100)) / kEff;
    const qGross = 1.2 * 1.005 * 0.5 * 15;
    expect(res[0].value).toBeCloseTo(kEff, 6);
    expect(res[1].value).toBeCloseTo(remPct, 5);
    expect(res[2].value).toBeCloseTo(t99, 5);
    expect(res[3].value).toBeCloseTo(0.81, 6);
    expect(res[4].value).toBeCloseTo(0.25 * qGross, 6);
    expect(res[5].value).toBeCloseTo(0.75 * qGross, 6);
    expect(res[4].value + res[5].value).toBeCloseTo(qGross, 6);

    const zeroTimeNoErv = calculate("hvac-cleanroom-ach-psychrometrics", {
      tMin: "0",
      epsErv: "0",
    });
    expect(zeroTimeNoErv[1].value).toBeCloseTo(100, 6);
    expect(zeroTimeNoErv[4].value).toBeCloseTo(qGross, 6);
    expect(zeroTimeNoErv[5].value).toBe(0);

    expect(() =>
      calculate("hvac-cleanroom-ach-psychrometrics", { etaHepa: "0" }),
    ).toThrow(/greater than 0/);
    expect(() =>
      calculate("hvac-cleanroom-ach-psychrometrics", { epsErv: "105" }),
    ).toThrow(/at most 100/);
    expect(
      studyToolsForCourse("hvac-cleanrooms-environmental-control").map(
        (t) => t.id,
      ),
    ).toEqual([
      "hvac-cleanroom-ach-psychrometrics",
      "water-ro-osmotic-uv-disinfection",
    ]);
    expect(studyToolsForCourse("lab-biosafety").map((t) => t.id)).toContain(
      "hvac-cleanroom-ach-psychrometrics",
    );
  });
});

describe("Wave 17C-1 new course study tools", () => {
  const wave17Ids: StudyToolId[] = [
    "semiconductor-pn-mosfet-lithography",
    "protein-folding-spr-library",
    "vision-stereo-depth-ransac",
    "water-ro-osmotic-uv-disinfection",
  ];

  it("reaches 91 tools covering 116 courses with strict camelCase field IDs, strict KaTeX, catalog parity, and clean synthetic/limitations copy", () => {
    expect(studyTools).toHaveLength(91);
    expect(studyToolCatalog).toHaveLength(91);
    expect(new Set(studyTools.flatMap((tool) => tool.courseIds)).size).toBe(
      116,
    );
    expect(
      studyTools.map(
        ({ id, category, chunk, title, description, courseIds }) => ({
          id,
          category,
          chunk,
          title,
          description,
          courseIds,
        }),
      ),
    ).toEqual(studyToolCatalog);

    const rawENotation = /\b\d+(?:\.\d+)?e[+-]?\d+\b/i;
    const strictCamelCase = /^[a-z][a-zA-Z0-9]*$/;
    for (const id of wave17Ids) {
      const tool = studyTools.find((item) => item.id === id)!;
      for (const field of tool.fields) {
        expect(field.id).toMatch(strictCamelCase);
      }
      const html = katex.renderToString(tool.equationTex, {
        displayMode: true,
        throwOnError: true,
        strict: "error",
      });
      expect(html).toContain("katex");
      expect(html).not.toContain("katex-error");
      expect(tool.assumptions.toLowerCase()).toContain("synthetic");
      expect(tool.assumptions.toLowerCase()).toContain("non-operational");
      expect(tool.assumptions.toLowerCase()).toContain("limitations");
      for (const text of [
        tool.title,
        tool.description,
        tool.equation,
        tool.assumptions,
        ...tool.fields.map((field) => field.label),
      ]) {
        expect(text).not.toMatch(rawENotation);
      }
      for (const row of calculate(id)) {
        expect(row.label).not.toMatch(rawENotation);
        expect(row.unit).not.toMatch(rawENotation);
      }
    }
  });

  it("computes long-channel MOSFET saturation/cutoff transfer and Rayleigh lithography half-pitch & DOF", () => {
    const res = calculate("semiconductor-pn-mosfet-lithography");
    expect(res[0].value).toBeCloseTo(1.2, 6);
    expect(res[1].value).toBeCloseTo(1.44, 6);
    expect(res[2].value).toBeCloseTo(2.4, 6);
    expect(res[3].value).toBeCloseTo((0.4 * 193) / 0.85, 6);
    expect(res[4].value).toBeCloseTo((0.5 * 193) / (0.85 * 0.85), 6);

    const cutoff = calculate("semiconductor-pn-mosfet-lithography", {
      vGs: "0.4",
    });
    expect(cutoff[0].value).toBe(0);
    expect(cutoff[1].value).toBe(0);
    expect(cutoff[2].value).toBe(0);

    const thresholdEdge = calculate("semiconductor-pn-mosfet-lithography", {
      vGs: "0.6",
    });
    expect(thresholdEdge[1].value).toBe(0);
    expect(thresholdEdge[2].value).toBe(0);

    expect(() =>
      calculate("semiconductor-pn-mosfet-lithography", { kN: "0" }),
    ).toThrow(/greater than 0/);
    expect(() =>
      calculate("semiconductor-pn-mosfet-lithography", { na: "0" }),
    ).toThrow(/greater than 0/);
    expect(() =>
      calculate("semiconductor-pn-mosfet-lithography", { na: "1.6" }),
    ).toThrow(/at most 1.5/);
    expect(
      studyToolsForCourse(
        "semiconductor-devices-photonics-microfabrication",
      ).map((t) => t.id),
    ).toEqual(["semiconductor-pn-mosfet-lithography"]);
  });

  it("computes two-state protein folding stability, SPR KD/occupancy, and Poisson library coverage", () => {
    const res = calculate("protein-folding-spr-library");
    const tK = 55 + 273.15;
    const tMeltK = 62 + 273.15;
    const expectedDg = -250 * (1 - tK / tMeltK);
    const expectedFold =
      100 / (1 + Math.exp(expectedDg / (8.314462618e-3 * tK)));
    expect(res[0].value).toBeCloseTo(expectedDg, 6);
    expect(res[1].value).toBeCloseTo(expectedFold, 6);
    expect(res[2].value).toBeCloseTo(10, 6);
    expect(res[3].value).toBeCloseTo((100 * 25) / 35, 6);
    expect(res[4].value).toBeCloseTo((1 - Math.exp(-3)) * 100, 6);

    const atTm = calculate("protein-folding-spr-library", {
      tempC: "62",
      ligandNm: "0",
      screenedN: "0",
    });
    expect(atTm[0].value).toBeCloseTo(0, 8);
    expect(atTm[1].value).toBeCloseTo(50, 6);
    expect(atTm[3].value).toBe(0);
    expect(atTm[4].value).toBe(0);

    const hotUnfolded = calculate("protein-folding-spr-library", {
      tempC: "120",
      dH: "5000",
    });
    expect(hotUnfolded[0].value).toBeGreaterThan(0);
    expect(hotUnfolded[1].value).toBeLessThan(1e-6);

    // ligandNm < kDNm branch (K_D = 100 nM, L = 25 nM -> occupancy = 20%)
    const subKd = calculate("protein-folding-spr-library", {
      kOff: "1e-2",
      kOn: "1e5",
      ligandNm: "25",
    });
    expect(subKd[2].value).toBeCloseTo(100, 6);
    expect(subKd[3].value).toBeCloseTo(20, 6);

    // arg > 700 clamp -> exact 0% folded (no NaN / overflow)
    const clampedUnfolded = calculate("protein-folding-spr-library", {
      tempC: "120",
      tMeltC: "20",
      dH: "500000",
    });
    expect(clampedUnfolded[1].value).toBe(0);

    // kDNm overflow throws clear range error
    expect(() =>
      calculate("protein-folding-spr-library", {
        kOff: "1e305",
        kOn: "1e-10",
      }),
    ).toThrow(/exceeds the calculator’s numeric range/);

    expect(() => calculate("protein-folding-spr-library", { dH: "0" })).toThrow(
      /greater than 0/,
    );
    expect(() =>
      calculate("protein-folding-spr-library", { kOn: "0" }),
    ).toThrow(/greater than 0/);
    expect(() =>
      calculate("protein-folding-spr-library", { libraryL: "0" }),
    ).toThrow(/greater than 0/);
    expect(
      studyToolsForCourse("protein-engineering-structural-bioinformatics").map(
        (t) => t.id,
      ),
    ).toEqual(["protein-folding-spr-library"]);
  });

  it("computes stereo disparity, quadratic depth uncertainty, lateral footprint, and RANSAC minimum trials", () => {
    const res = calculate("vision-stereo-depth-ransac");
    expect(res[0].value).toBeCloseTo(48, 6);
    expect(res[1].value).toBeCloseTo(2000 / 96, 6);
    expect(res[2].value).toBeCloseTo(2.5, 6);
    expect(res[3].value).toBe(34);

    const doubleDepth = calculate("vision-stereo-depth-ransac", {
      depthM: "4.0",
    });
    expect(doubleDepth[0].value).toBeCloseTo(res[0].value / 2, 6);
    expect(doubleDepth[1].value).toBeCloseTo(res[1].value * 4, 6);
    expect(doubleDepth[2].value).toBeCloseTo(res[2].value * 2, 6);

    const allInliers = calculate("vision-stereo-depth-ransac", {
      inlierFrac: "1",
    });
    expect(allInliers[3].value).toBe(1);

    // w^s underflows to 0 in double precision -> clear range error
    expect(() =>
      calculate("vision-stereo-depth-ransac", {
        inlierFrac: "1e-20",
        sampleSize: "20",
      }),
    ).toThrow(/underflows to zero/);

    expect(() =>
      calculate("vision-stereo-depth-ransac", { sampleSize: "3.5" }),
    ).toThrow(/integer/);
    expect(() =>
      calculate("vision-stereo-depth-ransac", { confProb: "1" }),
    ).toThrow(/strictly less than 1/);
    expect(() =>
      calculate("vision-stereo-depth-ransac", { inlierFrac: "0" }),
    ).toThrow(/greater than 0/);
    expect(
      studyToolsForCourse("computer-vision-perception-autonomous-robotics").map(
        (t) => t.id,
      ),
    ).toEqual(["vision-stereo-depth-ransac", "control-lqr-kalman-mpc-horizon"]);
  });

  it("computes concentration-polarized RO permeate flux and UV-C Chick–Watson disinfection", () => {
    const res = calculate("water-ro-osmotic-uv-disinfection");
    expect(res[0].value).toBeCloseTo(28.75, 6);
    expect(res[1].value).toBeCloseTo(26.25, 6);
    expect(res[2].value).toBeCloseTo(31.5, 6);
    expect(res[3].value).toBeCloseTo((0.23 * 40) / Math.LN10, 6);
    expect(res[4].value).toBeCloseTo(100 * Math.exp(-9.2), 6);
    expect(res[5].value).toBeCloseTo(100 * (1 - Math.exp(-9.2)), 6);
    expect(res[4].value + res[5].value).toBeCloseTo(100, 6);

    const belowOsmotic = calculate("water-ro-osmotic-uv-disinfection", {
      feedBar: "20",
      fluenceMjCm2: "0",
    });
    expect(belowOsmotic[1].value).toBe(0);
    expect(belowOsmotic[2].value).toBe(0);
    expect(belowOsmotic[3].value).toBe(0);
    expect(belowOsmotic[4].value).toBe(100);
    expect(belowOsmotic[5].value).toBe(0);

    expect(() =>
      calculate("water-ro-osmotic-uv-disinfection", { cpModulus: "0.95" }),
    ).toThrow(/at least 1/);
    expect(() =>
      calculate("water-ro-osmotic-uv-disinfection", { permCoeff: "0" }),
    ).toThrow(/greater than 0/);
    expect(() =>
      calculate("water-ro-osmotic-uv-disinfection", { kUv: "0" }),
    ).toThrow(/greater than 0/);
    expect(
      studyToolsForCourse(
        "water-resources-closed-loop-environmental-engineering",
      ).map((t) => t.id),
    ).toEqual([
      "water-ro-osmotic-uv-disinfection",
      "pv-array-battery-autonomy",
    ]);
  });
});

describe("Wave 18C-1 new course study tools & equation search index", () => {
  const wave18Ids: StudyToolId[] = [
    "imaging-ct-mri-ultrasound-snr",
    "power-buck-mosfet-bldc-drive",
    "catalysis-thiele-effectiveness-breakthrough",
    "epigenetics-methylation-gompertz-clock",
  ];

  it("keeps studyToolCatalog (91 tools, 116 courses) and STUDY_TOOL_EQUATIONS in exact sync with strict KaTeX and camelCase fields", () => {
    expect(studyToolCatalog).toHaveLength(91);
    expect(studyTools).toHaveLength(91);
    expect(
      new Set(studyToolCatalog.flatMap((tool) => tool.courseIds)).size,
    ).toBe(116);
    expect(Object.keys(STUDY_TOOL_EQUATIONS)).toHaveLength(91);
    for (const tool of studyTools) {
      expect(STUDY_TOOL_EQUATIONS[tool.id]).toBe(tool.equation);
    }

    const rawENotation = /\b\d+(?:\.\d+)?e[+-]?\d+\b/i;
    const strictCamelCase = /^[a-z][a-zA-Z0-9]*$/;
    for (const id of wave18Ids) {
      const tool = studyTools.find((item) => item.id === id)!;
      for (const field of tool.fields) {
        expect(field.id).toMatch(strictCamelCase);
      }
      const html = katex.renderToString(tool.equationTex, {
        displayMode: true,
        throwOnError: true,
        strict: "error",
      });
      expect(html).toContain("katex");
      expect(html).not.toContain("katex-error");
      expect(tool.assumptions.toLowerCase()).toContain("synthetic");
      expect(tool.assumptions.toLowerCase()).toContain("non-operational");
      expect(tool.assumptions.toLowerCase()).toContain("limitations");
      for (const text of [
        tool.title,
        tool.description,
        tool.equation,
        tool.assumptions,
        ...tool.fields.map((field) => field.label),
      ]) {
        expect(text).not.toMatch(rawENotation);
      }
      for (const row of calculate(id)) {
        expect(row.label).not.toMatch(rawENotation);
        expect(row.unit).not.toMatch(rawENotation);
      }
    }
  });

  it("computes CT HU, Beer–Lambert transmission, MRI SPGR Ernst angle, and ultrasound reflection with overflow/underflow guards", () => {
    const res = calculate("imaging-ct-mri-ultrasound-snr");
    const e1 = Math.exp(-20 / 1000);
    const ernstDeg = (Math.acos(e1) * 180) / Math.PI;
    const rad15 = (15 * Math.PI) / 180;
    const spgr15 = ((1 - e1) * Math.sin(rad15)) / (1 - e1 * Math.cos(rad15));
    const refl = ((7.8 - 1.63) / (7.8 + 1.63)) ** 2 * 100;

    expect(res[0].value).toBeCloseTo((1000 * (0.2 - 0.19)) / 0.19, 6);
    expect(res[1].value).toBeCloseTo(100 * Math.exp(-2), 6);
    expect(res[2].value).toBeCloseTo(ernstDeg, 6);
    expect(res[3].value).toBeCloseTo(spgr15, 6);
    expect(res[4].value).toBeCloseTo(refl, 6);
    expect(res[5].value).toBeCloseTo(100 - refl, 6);
    expect(res[4].value + res[5].value).toBeCloseTo(100, 8);

    // At Ernst angle, SPGR signal equals sqrt((1 - E1)/(1 + E1))
    const atErnst = calculate("imaging-ct-mri-ultrasound-snr", {
      flipDeg: String(ernstDeg),
    });
    expect(atErnst[3].value).toBeCloseTo(Math.sqrt((1 - e1) / (1 + e1)), 6);

    // Boundary flip angles 0° and 180° give exact zero SPGR signal
    expect(
      calculate("imaging-ct-mri-ultrasound-snr", { flipDeg: "0" })[3].value,
    ).toBe(0);
    expect(
      calculate("imaging-ct-mri-ultrasound-snr", { flipDeg: "180" })[3].value,
    ).toBe(0);

    // Matched acoustic impedances -> 0% reflection, 100% transmission, even at 1e300 MRayl
    const matched = calculate("imaging-ct-mri-ultrasound-snr", {
      z1Mrayl: "1e300",
      z2Mrayl: "1e300",
    });
    expect(matched[4].value).toBe(0);
    expect(matched[5].value).toBe(100);

    // Overflow / underflow guards
    expect(() =>
      calculate("imaging-ct-mri-ultrasound-snr", {
        trMs: "1e-320",
        t1Ms: "1e10",
      }),
    ).toThrow(/underflows|numeric range/);
    expect(() =>
      calculate("imaging-ct-mri-ultrasound-snr", {
        muTissueCm: "1e200",
        pathCm: "1e200",
      }),
    ).toThrow(/numeric range/);
    expect(() =>
      calculate("imaging-ct-mri-ultrasound-snr", { muWaterCm: "0" }),
    ).toThrow(/greater than 0/);
    expect(
      studyToolsForCourse("biomedical-imaging-medical-physics-diagnostics").map(
        (t) => t.id,
      ),
    ).toEqual([
      "imaging-ct-mri-ultrasound-snr",
      "rf-smith-vswr-friis-link-budget",
    ]);
  });

  it("computes buck converter duty, ripple, CCM/DCM margin, MOSFET losses, and thermal margin with domain/overflow guards", () => {
    const res = calculate("power-buck-mosfet-bldc-drive");
    expect(res[0].value).toBeCloseTo(0.5, 6);
    expect(res[1].value).toBeCloseTo(6 / 4.7, 6);
    expect(res[2].value).toBeCloseTo(5 - 3 / 4.7, 6);
    expect(res[3].value).toBeCloseTo(0.3125, 6);
    expect(res[4].value).toBeCloseTo(0.24, 6);
    expect(res[5].value).toBeCloseTo(0.5525, 6);
    expect(res[6].value).toBeCloseTo(47.1, 6);
    expect(res[7].value).toBeCloseTo(77.9, 6);

    // Zero load current -> zero loss, junction at ambient, negative CCM margin
    const noLoad = calculate("power-buck-mosfet-bldc-drive", { ioutA: "0" });
    expect(noLoad[2].value).toBeLessThan(0);
    expect(noLoad[5].value).toBe(0);
    expect(noLoad[6].value).toBe(25);

    // V_out = V_in -> duty = 1, ripple = 0
    const fullDuty = calculate("power-buck-mosfet-bldc-drive", { voutV: "24" });
    expect(fullDuty[0].value).toBe(1);
    expect(fullDuty[1].value).toBe(0);

    // Domain and numeric range guards
    expect(() =>
      calculate("power-buck-mosfet-bldc-drive", { voutV: "30" }),
    ).toThrow(/cannot exceed input bus voltage/);
    expect(() =>
      calculate("power-buck-mosfet-bldc-drive", {
        ambientC: "125",
        tJMaxC: "125",
      }),
    ).toThrow(/must exceed ambient/);
    expect(() =>
      calculate("power-buck-mosfet-bldc-drive", {
        tSwitchNs: "12000",
        freqKhz: "100",
      }),
    ).toThrow(/switching period/);
    expect(() =>
      calculate("power-buck-mosfet-bldc-drive", {
        inductanceUh: "1e200",
        freqKhz: "1e200",
      }),
    ).toThrow(/numeric range/);
    expect(
      studyToolsForCourse("power-electronics-motor-drives-actuation").map(
        (t) => t.id,
      ),
    ).toEqual([
      "power-buck-mosfet-bldc-drive",
      "servo-actuator-torque-inertia",
    ]);
  });

  it("computes spherical Thiele modulus, smooth effectiveness factor, Weisz–Prater, and breakthrough time across all regimes", () => {
    const res = calculate("catalysis-thiele-effectiveness-breakthrough");
    const phi = Math.SQRT2;
    const eta = (3 / (phi * phi)) * (phi / Math.tanh(phi) - 1);
    expect(res[0].value).toBeCloseTo(phi, 6);
    expect(res[1].value).toBeCloseTo(eta, 6);
    expect(res[2].value).toBeCloseTo(1.0, 6);
    expect(res[3].value).toBeCloseTo(30, 6);
    expect(res[4].value).toBeCloseTo(630, 6);
    expect(res[5].value).toBeCloseTo(10.5, 6);

    // Small-phi Taylor branch (phi = 1e-4) smoothly approaches 1 without cancellation
    const smallPhi = calculate("catalysis-thiele-effectiveness-breakthrough", {
      radiusMm: "0.001",
      kFirstS: "0.01",
      dEffCm2S: "0.01",
    });
    expect(smallPhi[0].value).toBeCloseTo(1e-4, 8);
    expect(smallPhi[1].value).toBeCloseTo(1 - 1e-8 / 15, 10);

    // Large-phi asymptotic branch (phi = 1000) avoids cosh/sinh overflow and equals 3*(phi-1)/phi^2
    const largePhi = calculate("catalysis-thiele-effectiveness-breakthrough", {
      radiusMm: "100",
      kFirstS: "100",
      dEffCm2S: "0.01",
    });
    expect(largePhi[0].value).toBeCloseTo(1000, 6);
    expect(largePhi[1].value).toBeCloseTo((3 * 999) / 1e6, 8);

    // Non-adsorbing tracer (capacityRatio = 0) -> t_st === t_void
    const nonAdsorbing = calculate(
      "catalysis-thiele-effectiveness-breakthrough",
      { capacityRatio: "0" },
    );
    expect(nonAdsorbing[4].value).toBeCloseTo(nonAdsorbing[3].value, 8);

    // Overflow guard on extreme k / D_eff
    expect(() =>
      calculate("catalysis-thiele-effectiveness-breakthrough", {
        kFirstS: "1e305",
        dEffCm2S: "1e-10",
      }),
    ).toThrow(/numeric range/);
    expect(
      studyToolsForCourse(
        "chemical-reaction-engineering-catalysis-separations",
      ).map((t) => t.id),
    ).toEqual(["catalysis-thiele-effectiveness-breakthrough"]);
  });

  it("computes bulk CpG methylation confounding, maintenance drift, and Gompertz MRDT with range guards", () => {
    const res = calculate("epigenetics-methylation-gompertz-clock");
    const expectedDrift = 0.9 * 0.995 ** 50;
    expect(res[0].value).toBeCloseTo(0.61, 6);
    expect(res[1].value).toBeCloseTo(-0.24, 6);
    expect(res[2].value).toBeCloseTo(expectedDrift, 6);
    expect(res[3].value).toBeCloseTo(0.9 - expectedDrift, 6);
    expect(res[4].value).toBeCloseTo(Math.LN2 / 0.085, 6);

    // Pure cell type 1 (f1 = 1) -> zero confounding shift; zero divisions -> zero maintenance loss
    const pure = calculate("epigenetics-methylation-gompertz-clock", {
      fracCellType1: "1",
      divisions: "0",
    });
    expect(pure[0].value).toBeCloseTo(0.85, 8);
    expect(pure[1].value).toBeCloseTo(0, 8);
    expect(pure[2].value).toBeCloseTo(0.9, 8);
    expect(pure[3].value).toBeCloseTo(0, 8);

    // Perfect fidelity (p_m = 1) retains beta0 even across many divisions
    const perfect = calculate("epigenetics-methylation-gompertz-clock", {
      maintenanceFidelity: "1",
      divisions: "1000",
    });
    expect(perfect[2].value).toBeCloseTo(0.9, 8);
    expect(perfect[3].value).toBeCloseTo(0, 8);

    // Overflow / underflow & domain guards
    expect(() =>
      calculate("epigenetics-methylation-gompertz-clock", {
        gompertzRatePerYr: "1e-320",
      }),
    ).toThrow(/numeric range/);
    expect(() =>
      calculate("epigenetics-methylation-gompertz-clock", {
        divisions: "1e308",
        maintenanceFidelity: "0.01",
      }),
    ).toThrow(/numeric range/);
    expect(() =>
      calculate("epigenetics-methylation-gompertz-clock", {
        fracCellType1: "1.2",
      }),
    ).toThrow(/at most 1/);
    expect(
      studyToolsForCourse("epigenetics-multiomics-aging-biomarkers").map(
        (t) => t.id,
      ),
    ).toEqual([
      "epigenetics-methylation-gompertz-clock",
      "flow-cytometry-compensation-poisson",
    ]);
  });

  it("references only existing disk course directories and covers every authored course across 91 tools", () => {
    const coursesDir = resolve(process.cwd(), "../content/courses");
    const diskCourses = new Set(
      readdirSync(coursesDir, { withFileTypes: true })
        .filter((entry) => entry.isDirectory())
        .map((entry) => entry.name),
    );
    expect(diskCourses.size).toBe(116);
    expect(studyToolCatalog).toHaveLength(91);

    const coveredCourses = new Set<string>();
    for (const item of studyToolCatalog) {
      for (const courseId of item.courseIds) {
        expect(diskCourses.has(courseId)).toBe(true);
        coveredCourses.add(courseId);
      }
    }
    expect(coveredCourses.size).toBe(diskCourses.size);
  });

  it("forbids production source files from importing eager studyTools, studyToolCurves, or unsplit category barrels", () => {
    const srcDir = resolve(process.cwd(), "src");
    const removedCategoryBarrels = [
      resolve(srcDir, "studyTools/facilitiesTools.ts"),
      resolve(srcDir, "studyToolCurves/facilitiesCurves.ts"),
      resolve(srcDir, "studyTools/regenerativeTools.ts"),
      resolve(srcDir, "studyToolCurves/regenerativeCurves.ts"),
      resolve(srcDir, "studyTools/foundationalTools.ts"),
      resolve(srcDir, "studyToolCurves/foundationalCurves.ts"),
      resolve(srcDir, "studyTools/autonomousTools.ts"),
      resolve(srcDir, "studyToolCurves/autonomousCurves.ts"),
    ];
    for (const removedPath of removedCategoryBarrels) {
      expect(existsSync(removedPath)).toBe(false);
    }

    const forbiddenBarrels = new Set([
      resolve(srcDir, "studyTools"),
      resolve(srcDir, "studyToolCurves"),
      resolve(srcDir, "studyTools/facilitiesTools"),
      resolve(srcDir, "studyToolCurves/facilitiesCurves"),
      resolve(srcDir, "studyTools/regenerativeTools"),
      resolve(srcDir, "studyToolCurves/regenerativeCurves"),
      resolve(srcDir, "studyTools/foundationalTools"),
      resolve(srcDir, "studyToolCurves/foundationalCurves"),
      resolve(srcDir, "studyTools/autonomousTools"),
      resolve(srcDir, "studyToolCurves/autonomousCurves"),
    ]);
    const excludedFiles = new Set([
      resolve(srcDir, "studyTools.ts"),
      resolve(srcDir, "studyToolCurves.ts"),
    ]);
    const directBarrelPattern =
      /^(?:\.\.?\/)+(?:studyTools|studyToolCurves)(?:\.[cm]?[jt]sx?)?$/;
    const importSpecifierPattern =
      /(?:from\s+|import\s*\(\s*|import\s+)(["'])([^"']+)\1/g;

    const productionFiles: string[] = [];
    const walk = (dir: string) => {
      for (const entry of readdirSync(dir, { withFileTypes: true })) {
        const fullPath = resolve(dir, entry.name);
        if (entry.isDirectory()) {
          walk(fullPath);
          continue;
        }
        if (
          !entry.isFile() ||
          !/\.tsx?$/.test(entry.name) ||
          /\.test\.tsx?$/.test(entry.name) ||
          excludedFiles.has(fullPath)
        ) {
          continue;
        }
        productionFiles.push(fullPath);
      }
    };
    walk(srcDir);

    expect(productionFiles.length).toBeGreaterThan(20);

    const offenders: string[] = [];
    for (const filePath of productionFiles) {
      const source = readFileSync(filePath, "utf8")
        .replace(/\/\*[\s\S]*?\*\//g, "")
        .replace(/^\s*\/\/.*$/gm, "");
      for (const match of source.matchAll(importSpecifierPattern)) {
        const specifier = match[2];
        if (!specifier.startsWith(".")) continue;
        const resolved = resolve(
          dirname(filePath),
          specifier.replace(/\.[cm]?[jt]sx?$/, ""),
        );
        if (
          forbiddenBarrels.has(resolved) ||
          directBarrelPattern.test(specifier)
        ) {
          offenders.push(`${relative(srcDir, filePath)} -> ${specifier}`);
        }
      }
    }

    expect(offenders).toEqual([]);
  });
});

describe("Wave 19C-1 new course study tools & internal facilities split", () => {
  const wave19Ids: StudyToolId[] = [
    "cryo-vitrification-warming-osmotic",
    "mass-spec-quadrupole-tof-resolution",
    "control-lqr-kalman-mpc-horizon",
    "plasma-lawson-vacuum-conductance",
  ];

  it("validates strict camelCase fields, strict KaTeX, catalog parity, and clean synthetic/limitations copy for all 4 Wave 19 tools", () => {
    expect(studyToolCatalog).toHaveLength(91);
    expect(studyTools).toHaveLength(91);
    expect(Object.keys(STUDY_TOOL_EQUATIONS)).toHaveLength(91);

    const rawENotation = /\b\d+(?:\.\d+)?e[+-]?\d+\b/i;
    const strictCamelCase = /^[a-z][a-zA-Z0-9]*$/;
    for (const id of wave19Ids) {
      const tool = studyTools.find((item) => item.id === id)!;
      expect(STUDY_TOOL_EQUATIONS[id]).toBe(tool.equation);
      for (const field of tool.fields) {
        expect(field.id).toMatch(strictCamelCase);
      }
      const html = katex.renderToString(tool.equationTex, {
        displayMode: true,
        throwOnError: true,
        strict: "error",
      });
      expect(html).toContain("katex");
      expect(html).not.toContain("katex-error");
      expect(tool.assumptions.toLowerCase()).toContain("synthetic");
      expect(tool.assumptions.toLowerCase()).toContain("non-operational");
      expect(tool.assumptions.toLowerCase()).toContain("limitations");
      for (const text of [
        tool.title,
        tool.description,
        tool.equation,
        tool.assumptions,
        ...tool.fields.map((field) => field.label),
      ]) {
        expect(text).not.toMatch(rawENotation);
      }
      for (const row of calculate(id)) {
        expect(row.label).not.toMatch(rawENotation);
        expect(row.unit).not.toMatch(rawENotation);
      }
    }
  });

  it("computes Boyle–van ’t Hoff equilibrium volume, vitrification rate margins, and spherical nanowarming gradient", () => {
    const res = calculate("cryo-vitrification-warming-osmotic");
    expect(res[0].value).toBeCloseTo(0.5, 8);
    expect(res[1].value).toBeCloseTo(-50, 8);
    expect(res[2].value).toBeCloseTo(4.8, 8);
    expect(res[3].value).toBeCloseTo(96, 8);
    expect(res[4].value).toBeCloseTo(1.6, 8);
    expect(res[5].value).toBeCloseTo(100 / 3, 6);
    expect(res[6].value).toBeCloseTo(Math.sqrt(30), 6);

    const isotonic = calculate("cryo-vitrification-warming-osmotic", {
      mExtOsm: "300",
      vB: "0",
    });
    expect(isotonic[0].value).toBeCloseTo(1, 8);
    expect(isotonic[1].value).toBeCloseTo(0, 8);

    expect(() =>
      calculate("cryo-vitrification-warming-osmotic", { vB: "1" }),
    ).toThrow(/strictly less than 1/);
    expect(() =>
      calculate("cryo-vitrification-warming-osmotic", { mExtOsm: "0" }),
    ).toThrow(/greater than 0/);
    expect(() =>
      calculate("cryo-vitrification-warming-osmotic", { radiusMm: "1e200" }),
    ).toThrow(/numeric range/);
    expect(
      studyToolsForCourse(
        "cryobiology-biopreservation-low-temperature-biophysics",
      ).map((t) => t.id),
    ).toEqual(["cryo-vitrification-warming-osmotic"]);
    expect(
      studyToolsForCourse("cell-culture-practice").map((t) => t.id),
    ).toContain("cryo-vitrification-warming-osmotic");
  });

  it("computes linear TOF drift time, quadrupole Mathieu q & cutoff, resolving power, and signed ppm error", () => {
    const res = calculate("mass-spec-quadrupole-tof-resolution");
    const uKg = 1.6605390666e-27;
    const elemCharge = 1.602176634e-19;
    const mzKgPerC = (500 * uKg) / elemCharge;
    const expectedTofUs = 1.5 * Math.sqrt(mzKgPerC / 40000) * 1e6;
    const r0Omega = 4e-3 * 2 * Math.PI * 1e6;
    const expectedQ = (4 * 400) / (mzKgPerC * r0Omega * r0Omega);
    expect(res[0].value).toBeCloseTo(500, 8);
    expect(res[1].value).toBeCloseTo(expectedTofUs, 6);
    expect(res[2].value).toBeCloseTo(expectedQ, 6);
    expect(res[3].value).toBe(1);
    expect(res[4].value).toBeCloseTo((500 * expectedQ) / 0.908, 6);
    expect(res[5].value).toBeCloseTo(20000, 8);
    expect(res[6].value).toBeCloseTo(2.0, 8);

    // Unstable RF-only regime when RF voltage drives q >= 0.908; negative mass error -> negative ppm
    const unstable = calculate("mass-spec-quadrupole-tof-resolution", {
      rfVoltV: "900",
      massErrorMda: "-1.5",
    });
    expect(unstable[2].value).toBeGreaterThan(0.908);
    expect(unstable[3].value).toBe(0);
    expect(unstable[6].value).toBeCloseTo(-1.5, 8);

    expect(() =>
      calculate("mass-spec-quadrupole-tof-resolution", { chargeZ: "1.5" }),
    ).toThrow(/integer/);
    expect(() =>
      calculate("mass-spec-quadrupole-tof-resolution", {
        rodRadiusMm: "1e200",
        rfFreqMhz: "1e200",
      }),
    ).toThrow(/numeric range/);
    expect(
      studyToolsForCourse(
        "mass-spectrometry-proteomics-bioanalytical-instrumentation",
      ).map((t) => t.id),
    ).toEqual(["mass-spec-quadrupole-tof-resolution"]);
    expect(studyToolsForCourse("organic-chemistry").map((t) => t.id)).toContain(
      "mass-spec-quadrupole-tof-resolution",
    );
  });

  it("solves scalar DARE LQR and steady-state Kalman duality across unstable, golden-ratio, and zero-noise limits", () => {
    const res = calculate("control-lqr-kalman-mpc-horizon");
    const [sDare, kLqr, aCl, jStar, lKal, pPost, xN] = res.map((r) => r.value);
    // Exact DARE residual check: S = Q + a^2 S - a^2 b^2 S^2 / (R + b^2 S)
    const dareRhs =
      4 +
      1.05 ** 2 * sDare -
      (1.05 ** 2 * 0.25 * sDare * sDare) / (1 + 0.25 * sDare);
    expect(sDare).toBeCloseTo(dareRhs, 10);
    expect(Math.abs(aCl)).toBeLessThan(1);
    expect(aCl).toBeCloseTo(1.05 - 0.5 * kLqr, 10);
    expect(jStar).toBeCloseTo(sDare * 4, 8);
    expect(xN).toBeCloseTo(2 * aCl ** 12, 10);
    // Exact Kalman steady-state recursion: P^- = W + a^2 P^+, L = c P^- / (c^2 P^- + V)
    const pPrior = 0.2 + 1.05 ** 2 * pPost;
    expect(lKal).toBeCloseTo(pPrior / (pPrior + 0.5), 10);
    expect(pPost).toBeCloseTo((1 - lKal) * pPrior, 10);

    // Classic unit integrator golden-ratio check (a=1, b=1, Q=1, R=1)
    const golden = calculate("control-lqr-kalman-mpc-horizon", {
      plantA: "1",
      inputB: "1",
      qWeight: "1",
      rWeight: "1",
    });
    const phi = (1 + Math.sqrt(5)) / 2;
    expect(golden[0].value).toBeCloseTo(phi, 10);
    expect(golden[1].value).toBeCloseTo(1 / phi, 10);
    expect(golden[2].value).toBeCloseTo(2 - phi, 10);

    // Zero process noise: stable plant converges to zero variance, unstable plant retains positive P+
    const zeroWStable = calculate("control-lqr-kalman-mpc-horizon", {
      plantA: "0.7",
      procVarW: "0",
    });
    expect(zeroWStable[4].value).toBe(0);
    expect(zeroWStable[5].value).toBe(0);

    const zeroWUnstable = calculate("control-lqr-kalman-mpc-horizon", {
      plantA: "1.2",
      procVarW: "0",
    });
    expect(zeroWUnstable[4].value).toBeGreaterThan(0);
    expect(zeroWUnstable[5].value).toBeGreaterThan(0);

    expect(() =>
      calculate("control-lqr-kalman-mpc-horizon", { inputB: "0" }),
    ).toThrow(/controllable/);
    expect(() =>
      calculate("control-lqr-kalman-mpc-horizon", { measC: "0" }),
    ).toThrow(/observable/);
    expect(() =>
      calculate("control-lqr-kalman-mpc-horizon", { horizonN: "10.5" }),
    ).toThrow(/integer/);
    expect(() =>
      calculate("control-lqr-kalman-mpc-horizon", {
        qWeight: "1e200",
        rWeight: "1e200",
      }),
    ).toThrow(/numeric range/);
    expect(
      studyToolsForCourse(
        "optimal-control-state-estimation-robot-manipulation",
      ).map((t) => t.id),
    ).toEqual(["control-lqr-kalman-mpc-horizon"]);
    expect(studyToolsForCourse("feedback-control").map((t) => t.id)).toContain(
      "control-lqr-kalman-mpc-horizon",
    );
  });

  it("computes electron Debye length, Lawson D–T triple-product ratio, series conductance, and UHV pump-down", () => {
    const res = calculate("plasma-lawson-vacuum-conductance");
    const eps0 = 8.8541878128e-12;
    const elemCharge = 1.602176634e-19;
    const expectedDebyeUm =
      Math.sqrt((eps0 * 15000) / (1e20 * elemCharge)) * 1e6;
    const expectedSEff = (500 * 250) / 750;
    const expectedTau = 200 / expectedSEff;
    const expectedPInf = 0.0001 / expectedSEff;
    const expectedP10 =
      expectedPInf + (1 - expectedPInf) * Math.exp(-10 / expectedTau);

    expect(res[0].value).toBeCloseTo(expectedDebyeUm, 6);
    expect(res[1].value).toBeCloseTo(4.5, 8);
    expect(res[2].value).toBeCloseTo(1.5, 8);
    expect(res[3].value).toBeCloseTo(expectedSEff, 8);
    expect(res[4].value).toBeCloseTo(expectedTau, 8);
    expect(res[5].value).toBeCloseTo(expectedPInf, 12);
    expect(res[6].value).toBeCloseTo(expectedP10, 10);

    // Zero time returns exact initial pressure; zero outgassing yields exact zero base pressure
    const zeroOutgas = calculate("plasma-lawson-vacuum-conductance", {
      outgasPaLs: "0",
      pumpTimeS: "0",
    });
    expect(zeroOutgas[5].value).toBe(0);
    expect(zeroOutgas[6].value).toBeCloseTo(1.0, 10);

    // Large symmetric pumpSpeedLs and conductanceLs stay finite via overflow-safe series formula
    const hugeVacuum = calculate("plasma-lawson-vacuum-conductance", {
      pumpSpeedLs: "1e200",
      conductanceLs: "1e200",
      volumeL: "1e200",
    });
    expect(hugeVacuum[3].value).toBeCloseTo(0.5e200, -190);
    expect(hugeVacuum[4].value).toBeCloseTo(2, 8);

    expect(() =>
      calculate("plasma-lawson-vacuum-conductance", { densityE20: "1e308" }),
    ).toThrow(/numeric range/);
    expect(
      studyToolsForCourse("plasma-physics-fusion-vacuum-cryogenic-systems").map(
        (t) => t.id,
      ),
    ).toEqual(["plasma-lawson-vacuum-conductance"]);
  });

  it("covers all facilities-nuclear catalog tools across all three split chunks with zero duplicates and matching calculations", async () => {
    clearStudyToolChunkCache();
    const [coreMod, reactorMod, energyMod] = await Promise.all([
      loadStudyToolChunkForTool("habitat-ledger"),
      loadStudyToolChunkForTool("reactor-six-factor"),
      loadStudyToolChunkForTool("plasma-lawson-vacuum-conductance"),
    ]);
    const expectedIds = studyToolCatalog
      .filter((meta) => meta.category === "facilities-nuclear")
      .map((meta) => meta.id);
    const combinedSpecs = [
      ...coreMod.specs,
      ...reactorMod.specs,
      ...energyMod.specs,
    ];
    expect(coreMod.category).toBe("facilities-nuclear");
    expect(reactorMod.category).toBe("facilities-nuclear");
    expect(energyMod.category).toBe("facilities-nuclear");
    expect(combinedSpecs).toHaveLength(28);
    expect(new Set(combinedSpecs.map((s) => s.id)).size).toBe(28);
    expect(new Set(combinedSpecs.map((s) => s.id))).toEqual(
      new Set(expectedIds),
    );

    // Exercises facilitiesCoreTools, facilitiesNuclearReactorTools and facilitiesRadiationEnergyTools
    for (const [mod, id] of [
      [coreMod, "habitat-ledger"],
      [reactorMod, "reactor-six-factor"],
      [energyMod, "plasma-lawson-vacuum-conductance"],
    ] as const) {
      const tool = mod.specs.find((s) => s.id === id)!;
      const input = Object.fromEntries(
        [...tool.fields, ...(tool.controls ?? [])].map((f) => [
          f.id,
          f.initial,
        ]),
      );
      const chunkResult = mod.calculate(tool, input);
      expect(chunkResult.length).toBeGreaterThan(0);
      expect(chunkResult).toEqual(calculateStudyTool(tool, input));
      expect(mod.buildCurve(tool, input)).not.toBeNull();
    }
    const unknownTool = studyTools.find((t) => t.id === "dilution")!;
    const unknownInput = Object.fromEntries(
      [...unknownTool.fields, ...(unknownTool.controls ?? [])].map((f) => [
        f.id,
        f.initial,
      ]),
    );
    expect(() => coreMod.calculate(unknownTool, unknownInput)).toThrow(
      /Unknown facilities-core study tool/,
    );
    expect(coreMod.buildCurve(unknownTool, unknownInput)).toBeNull();
  });

  it("loads only the single required facilities-nuclear sub-chunk per tool and maps all 91 catalog tools across 9 chunks with zero duplicates", async () => {
    clearStudyToolChunkCache();
    expect(studyToolChunkForTool("habitat-ledger")).toBe("facilities-core");
    expect(studyToolChunkForTool("reactor-six-factor")).toBe(
      "facilities-nuclear-reactor",
    );
    expect(studyToolChunkForTool("plasma-lawson-vacuum-conductance")).toBe(
      "facilities-radiation-energy",
    );
    expect(studyToolChunkModuleName("facilities-core")).toBe(
      "facilitiesCoreTools",
    );
    expect(studyToolChunkModuleName("facilities-nuclear-reactor")).toBe(
      "facilitiesNuclearReactorTools",
    );
    expect(studyToolChunkModuleName("facilities-radiation-energy")).toBe(
      "facilitiesRadiationEnergyTools",
    );

    const coreMod = await loadStudyToolChunkForTool("habitat-ledger");
    expect(coreMod.specs.some((s) => s.id === "habitat-ledger")).toBe(true);
    expect(getCachedStudyToolChunkForTool("habitat-outage")).toBe(coreMod);
    expect(getCachedStudyToolChunkForTool("reactor-six-factor")).toBeNull();
    expect(
      getCachedStudyToolChunkForTool("plasma-lawson-vacuum-conductance"),
    ).toBeNull();

    clearStudyToolChunkCache();
    const reactorMod = await loadStudyToolChunkForTool("reactor-six-factor");
    expect(reactorMod.specs.some((s) => s.id === "reactor-six-factor")).toBe(
      true,
    );
    expect(getCachedStudyToolChunkForTool("fuel-pin-radial-conduction")).toBe(
      reactorMod,
    );
    expect(
      getCachedStudyToolChunkForTool("plasma-lawson-vacuum-conductance"),
    ).toBeNull();
    expect(getCachedStudyToolChunkForTool("habitat-ledger")).toBeNull();

    clearStudyToolChunkCache();
    const energyMod = await loadStudyToolChunkForTool(
      "plasma-lawson-vacuum-conductance",
    );
    expect(
      energyMod.specs.some((s) => s.id === "plasma-lawson-vacuum-conductance"),
    ).toBe(true);
    expect(getCachedStudyToolChunkForTool("pv-array-battery-autonomy")).toBe(
      energyMod,
    );
    expect(getCachedStudyToolChunkForTool("reactor-six-factor")).toBeNull();

    // Every catalog tool declares a chunk key that matches the loaded chunk specs and calculateStudyTool output
    const loadedChunks = new Map<string, typeof coreMod>();
    for (const meta of studyToolCatalog) {
      expect(studyToolChunkForTool(meta.id)).toBe(meta.chunk);
      const mod = await loadStudyToolChunkForTool(meta.id);
      loadedChunks.set(meta.chunk, mod);
      const spec = mod.specs.find((item) => item.id === meta.id);
      expect(spec).toBeDefined();
      const input = Object.fromEntries(
        [...spec!.fields, ...(spec!.controls ?? [])].map((f) => [
          f.id,
          f.initial,
        ]),
      );
      expect(calculateStudyTool(spec!, input)).toEqual(
        mod.calculate(spec!, input),
      );
    }

    // All 9 submodules cover 100% of studyToolCatalog with zero duplicates and matching order in studyTools
    expect(loadedChunks.size).toBe(9);
    const allChunkToolIds = [...loadedChunks.values()].flatMap((mod) =>
      mod.specs.map((spec) => spec.id),
    );
    expect(allChunkToolIds).toHaveLength(studyToolCatalog.length);
    expect(new Set(allChunkToolIds).size).toBe(studyToolCatalog.length);
    expect(new Set(allChunkToolIds)).toEqual(
      new Set(studyToolCatalog.map((meta) => meta.id)),
    );
    expect(studyTools.map((tool) => tool.id)).toEqual(
      studyToolCatalog.map((meta) => meta.id),
    );

    // Unregistered tool ID logs static integrity error at console.error and throws
    const errorSpy = vi.spyOn(console, "error").mockImplementation(() => {});
    try {
      expect(() =>
        studyToolChunkForTool("nonexistent-tool" as StudyToolId),
      ).toThrow(/not registered in studyToolCatalog/);
      expect(errorSpy).toHaveBeenCalledWith(
        expect.stringContaining('"nonexistent-tool"'),
      );
    } finally {
      errorSpy.mockRestore();
    }
  });
});

describe("Wave 20C-1 new course study tools & regenerative/foundational internal chunk splits", () => {
  const wave20Ids: StudyToolId[] = [
    "neuro-hodgkin-huxley-cable-length",
    "algo-complexity-amdahl-roofline-queue",
    "rf-smith-vswr-friis-link-budget",
    "fea-cfd-mesh-gci-cfl-peclet",
  ];

  it("validates strict camelCase fields, strict KaTeX, catalog parity, and clean synthetic/limitations copy for all 4 Wave 20 tools", () => {
    expect(studyToolCatalog).toHaveLength(91);
    expect(studyTools).toHaveLength(91);
    expect(Object.keys(STUDY_TOOL_EQUATIONS)).toHaveLength(91);

    const rawENotation = /\b\d+(?:\.\d+)?e[+-]?\d+\b/i;
    const strictCamelCase = /^[a-z][a-zA-Z0-9]*$/;
    for (const id of wave20Ids) {
      const tool = studyTools.find((item) => item.id === id)!;
      expect(STUDY_TOOL_EQUATIONS[id]).toBe(tool.equation);
      for (const field of tool.fields) {
        expect(field.id).toMatch(strictCamelCase);
      }
      const html = katex.renderToString(tool.equationTex, {
        displayMode: true,
        throwOnError: true,
        strict: "error",
      });
      expect(html).toContain("katex");
      expect(html).not.toContain("katex-error");
      expect(tool.assumptions.toLowerCase()).toContain("synthetic");
      expect(tool.assumptions.toLowerCase()).toContain("non-operational");
      expect(tool.assumptions.toLowerCase()).toContain("limitations");
      for (const text of [
        tool.title,
        tool.description,
        tool.equation,
        tool.assumptions,
        ...tool.fields.map((field) => field.label),
      ]) {
        expect(text).not.toMatch(rawENotation);
      }
      for (const row of calculate(id)) {
        expect(row.label).not.toMatch(rawENotation);
        expect(row.unit).not.toMatch(rawENotation);
      }
    }
  });

  it("computes passive dendritic cable length constant, time constant, attenuation, and velocity scaling", () => {
    const res = calculate("neuro-hodgkin-huxley-cable-length");
    const expectedLambda = 50 * Math.sqrt((20000 * 2) / 150);
    const expectedX = 500 / expectedLambda;
    expect(res[0].value).toBeCloseTo(expectedLambda, 6);
    expect(res[1].value).toBeCloseTo(20, 8);
    expect(res[2].value).toBeCloseTo(expectedX, 6);
    expect(res[3].value).toBeCloseTo(100 * Math.exp(-expectedX), 6);
    expect(res[4].value).toBeCloseTo(Math.SQRT2, 6);
    expect(res[5].value).toBeCloseTo(12, 8);
    expect(res[6].value).toBeCloseTo(6 * Math.SQRT2, 6);

    // Zero axial distance returns 100% voltage; distance x = lambda returns 100/e %
    const atOrigin = calculate("neuro-hodgkin-huxley-cable-length", {
      distanceUm: "0",
    });
    expect(atOrigin[2].value).toBe(0);
    expect(atOrigin[3].value).toBe(100);

    const atOneLambda = calculate("neuro-hodgkin-huxley-cable-length", {
      distanceUm: String(expectedLambda),
    });
    expect(atOneLambda[2].value).toBeCloseTo(1, 8);
    expect(atOneLambda[3].value).toBeCloseTo(100 * Math.exp(-1), 6);

    // Overflow & validation guards
    expect(() =>
      calculate("neuro-hodgkin-huxley-cable-length", {
        rMemOhmCm2: "1e308",
        rAxialOhmCm: "1e-10",
      }),
    ).toThrow(/numeric range/);
    expect(() =>
      calculate("neuro-hodgkin-huxley-cable-length", { diameterUm: "0" }),
    ).toThrow(/greater than 0/);
    expect(
      studyToolsForCourse("quantitative-neuroscience-neural-engineering").map(
        (t) => t.id,
      ),
    ).toEqual(["neuro-hodgkin-huxley-cable-length"]);
    expect(studyToolsForCourse("physiology").map((t) => t.id)).toContain(
      "neuro-hodgkin-huxley-cable-length",
    );
  });

  it("computes Amdahl speedup, roofline attainable GFLOP/s, and M/M/1 queue response with stability guards", () => {
    const res = calculate("algo-complexity-amdahl-roofline-queue");
    expect(res[0].value).toBeCloseTo(10 / 3, 6);
    expect(res[1].value).toBeCloseTo((10 / 24) * 100, 6);
    expect(res[2].value).toBeCloseTo(5.0, 8);
    expect(res[3].value).toBeCloseTo(240, 8);
    expect(res[4].value).toBeCloseTo(0.6, 8);
    expect(res[5].value).toBeCloseTo(0.25, 8);
    expect(res[6].value).toBeCloseTo(0.15, 8);
    expect(res[7].value).toBeCloseTo(1.5, 8);

    // Zero arrival rate gives zero queue wait and response W = 1/mu; high intensity saturates at peak compute
    const idleCompute = calculate("algo-complexity-amdahl-roofline-queue", {
      arrivalRate: "0",
      arithIntensity: "12",
    });
    expect(idleCompute[3].value).toBe(400);
    expect(idleCompute[4].value).toBe(0);
    expect(idleCompute[5].value).toBeCloseTo(0.1, 8);
    expect(idleCompute[6].value).toBe(0);
    expect(idleCompute[7].value).toBe(0);

    // Stability and validation guards (rho >= 1, non-integer p, overflow)
    expect(() =>
      calculate("algo-complexity-amdahl-roofline-queue", {
        arrivalRate: "10",
        serviceRate: "10",
      }),
    ).toThrow(/unstable/);
    expect(() =>
      calculate("algo-complexity-amdahl-roofline-queue", {
        arrivalRate: "12",
        serviceRate: "10",
      }),
    ).toThrow(/unstable/);
    expect(() =>
      calculate("algo-complexity-amdahl-roofline-queue", { workers: "4.5" }),
    ).toThrow(/integer/);
    expect(() =>
      calculate("algo-complexity-amdahl-roofline-queue", {
        arrivalRate: "0",
        serviceRate: "1e-320",
      }),
    ).toThrow(/numeric range/);
    expect(
      studyToolsForCourse("algorithms-data-structures-scientific-software").map(
        (t) => t.id,
      ),
    ).toEqual([
      "algo-complexity-amdahl-roofline-queue",
      "rtos-rms-edf-schedulability-jitter",
    ]);
    expect(studyToolsForCourse("programming").map((t) => t.id)).toContain(
      "algo-complexity-amdahl-roofline-queue",
    );
  });

  it("computes RF reflection |Γ|, VSWR, return loss, mismatch efficiency, and two-stage Friis noise cascade", () => {
    const res = calculate("rf-smith-vswr-friis-link-budget");
    const expectedGamma = 1 / Math.sqrt(13);
    const expectedVswr = (1 + expectedGamma) / (1 - expectedGamma);
    const expectedRl = 10 * Math.log10(13);
    const expectedFtot = 10 ** 0.15 + (10 ** 0.6 - 1) / 100;
    expect(res).toHaveLength(6);
    expect(res[0].value).toBeCloseTo(expectedGamma, 6);
    expect(res[1].value).toBeCloseTo(expectedVswr, 6);
    expect(res[2].value).toBeCloseTo(expectedRl, 6);
    expect(res[3].value).toBeCloseTo((12 / 13) * 100, 6);
    expect(res[4].value).toBeCloseTo(expectedFtot, 6);
    expect(res[5].value).toBeCloseTo(10 * Math.log10(expectedFtot), 6);

    // Exact match omits Return Loss (infinite dB) while returning |Γ|=0, VSWR=1, 100% efficiency
    const matched = calculate("rf-smith-vswr-friis-link-budget", {
      rLoadOhm: "50",
      xLoadOhm: "0",
    });
    expect(matched).toHaveLength(5);
    expect(matched[0].value).toBe(0);
    expect(matched[1].value).toBe(1);
    expect(matched[2].value).toBe(100);

    // Large symmetric impedances stay finite without overflow
    const scaled = calculate("rf-smith-vswr-friis-link-budget", {
      z0Ohm: "5e299",
      rLoadOhm: "7.5e299",
      xLoadOhm: "2.5e299",
    });
    expect(scaled[0].value).toBeCloseTo(expectedGamma, 6);

    // Purely reactive load (R_L = 0 -> |Γ| = 1) triggers VSWR singularity guard
    expect(() =>
      calculate("rf-smith-vswr-friis-link-budget", { rLoadOhm: "0" }),
    ).toThrow(/VSWR diverges/);
    expect(() =>
      calculate("rf-smith-vswr-friis-link-budget", {
        rLoadOhm: "1e-15",
        xLoadOhm: "50",
      }),
    ).toThrow(/VSWR diverges/);
    expect(
      studyToolsForCourse("rf-microwave-electromagnetics-antennas").map(
        (t) => t.id,
      ),
    ).toEqual(["rf-smith-vswr-friis-link-budget"]);
    expect(studyToolsForCourse("physics-em").map((t) => t.id)).toContain(
      "rf-smith-vswr-friis-link-budget",
    );
  });

  it("computes Richardson GCI₂₁, extrapolated φ_ext, advective CFL, and cell Péclet number with r <= 1 guards", () => {
    const res = calculate("fea-cfd-mesh-gci-cfl-peclet");
    expect(res).toHaveLength(6);
    expect(res[0].value).toBeCloseTo(1.5, 8);
    expect(res[1].value).toBeCloseTo(0.625, 8);
    expect(res[2].value).toBeCloseTo(100.5, 8);
    expect(res[3].value).toBeCloseTo(0.6, 8);
    expect(res[4].value).toBeCloseTo(1.5, 8);
    expect(res[5].value).toBeCloseTo(0.01 / 1.5, 8);

    // Zero velocity omits explicit Δt_max and gives CFL = 0, Pe_c = 0; equal grids give GCI = 0
    const staticGrid = calculate("fea-cfd-mesh-gci-cfl-peclet", {
      phiMedium: "100.0",
      velocityMs: "0",
    });
    expect(staticGrid).toHaveLength(5);
    expect(staticGrid[0].value).toBe(0);
    expect(staticGrid[1].value).toBe(0);
    expect(staticGrid[2].value).toBe(100);
    expect(staticGrid[3].value).toBe(0);
    expect(staticGrid[4].value).toBe(0);

    // Singularity and overflow guards (r <= 1, phiFine = 0, huge r^p)
    expect(() =>
      calculate("fea-cfd-mesh-gci-cfl-peclet", { refinementRatio: "1" }),
    ).toThrow(/strictly greater than 1/);
    expect(() =>
      calculate("fea-cfd-mesh-gci-cfl-peclet", { refinementRatio: "0.5" }),
    ).toThrow(/strictly greater than 1/);
    expect(() =>
      calculate("fea-cfd-mesh-gci-cfl-peclet", { phiFine: "0" }),
    ).toThrow(/must be non-zero/);
    expect(() =>
      calculate("fea-cfd-mesh-gci-cfl-peclet", {
        refinementRatio: "1e100",
        orderP: "10",
      }),
    ).toThrow(/numeric range/);
    expect(
      studyToolsForCourse("computational-mechanics-fem-cfd-multiphysics").map(
        (t) => t.id,
      ),
    ).toEqual(["fea-cfd-mesh-gci-cfl-peclet"]);
    expect(studyToolsForCourse("numerical-methods").map((t) => t.id)).toContain(
      "fea-cfd-mesh-gci-cfl-peclet",
    );
  });

  it("splits regenerative and foundational chunks lazily and covers all category catalog tools with zero duplicates", async () => {
    clearStudyToolChunkCache();
    expect(studyToolChunkForTool("neuro-hodgkin-huxley-cable-length")).toBe(
      "regenerative-bio",
    );
    expect(studyToolChunkForTool("cryo-vitrification-warming-osmotic")).toBe(
      "regenerative-delivery-tissue",
    );
    expect(studyToolChunkForTool("rf-smith-vswr-friis-link-budget")).toBe(
      "foundational-math-physics",
    );
    expect(studyToolChunkForTool("fea-cfd-mesh-gci-cfl-peclet")).toBe(
      "foundational-math-physics",
    );
    expect(studyToolChunkForTool("dilution")).toBe(
      "foundational-chem-analytical",
    );
    expect(studyToolChunkForTool("algo-complexity-amdahl-roofline-queue")).toBe(
      "autonomous-computing",
    );
    expect(studyToolChunkModuleName("regenerative-bio")).toBe(
      "regenerativeBioTools",
    );
    expect(studyToolChunkModuleName("regenerative-delivery-tissue")).toBe(
      "regenerativeDeliveryTissueTools",
    );
    expect(studyToolChunkModuleName("foundational-math-physics")).toBe(
      "foundationalMathPhysicsTools",
    );
    expect(studyToolChunkModuleName("foundational-chem-analytical")).toBe(
      "foundationalChemAnalyticalTools",
    );

    // Loading regenerative-bio must NOT load regenerative-delivery-tissue
    const bioMod = await loadStudyToolChunkForTool(
      "neuro-hodgkin-huxley-cable-length",
    );
    expect(getCachedStudyToolChunkForTool("wlc-polymer-force")).toBe(bioMod);
    expect(
      getCachedStudyToolChunkForTool("cryo-vitrification-warming-osmotic"),
    ).toBeNull();
    const deliveryMod = await loadStudyToolChunkForTool(
      "cryo-vitrification-warming-osmotic",
    );
    const regenIds = [...bioMod.specs, ...deliveryMod.specs].map((s) => s.id);
    expect(regenIds).toHaveLength(22);
    expect(new Set(regenIds).size).toBe(22);
    expect(new Set(regenIds)).toEqual(
      new Set(
        studyToolCatalog
          .filter((m) => m.category === "regenerative")
          .map((m) => m.id),
      ),
    );

    // Loading foundational-math-physics must NOT load foundational-chem-analytical
    clearStudyToolChunkCache();
    const mathPhysMod = await loadStudyToolChunkForTool(
      "rf-smith-vswr-friis-link-budget",
    );
    expect(getCachedStudyToolChunkForTool("fea-cfd-mesh-gci-cfl-peclet")).toBe(
      mathPhysMod,
    );
    expect(getCachedStudyToolChunkForTool("dilution")).toBeNull();
    const chemAnalytMod = await loadStudyToolChunkForTool("dilution");
    const foundIds = [...mathPhysMod.specs, ...chemAnalytMod.specs].map(
      (s) => s.id,
    );
    expect(foundIds).toHaveLength(24);
    expect(new Set(foundIds).size).toBe(24);
    expect(new Set(foundIds)).toEqual(
      new Set(
        studyToolCatalog
          .filter((m) => m.category === "foundational")
          .map((m) => m.id),
      ),
    );
  });
});

describe("Wave 21 new course study tools & autonomous internal chunk split", () => {
  const wave21Ids: StudyToolId[] = [
    "pkpd-two-compartment-emax",
    "flow-cytometry-compensation-poisson",
    "rtos-rms-edf-schedulability-jitter",
    "hydrogel-flory-rehner-bioink-shear",
  ];

  it("validates strict camelCase fields, strict KaTeX, catalog parity (91 tools), and clean synthetic/limitations copy for all 4 Wave 21 tools", () => {
    expect(studyToolCatalog).toHaveLength(91);
    expect(studyTools).toHaveLength(91);
    expect(Object.keys(STUDY_TOOL_EQUATIONS)).toHaveLength(91);

    const rawENotation = /\b\d+(?:\.\d+)?e[+-]?\d+\b/i;
    const strictCamelCase = /^[a-z][a-zA-Z0-9]*$/;
    for (const id of wave21Ids) {
      const tool = studyTools.find((item) => item.id === id)!;
      expect(STUDY_TOOL_EQUATIONS[id]).toBe(tool.equation);
      for (const field of tool.fields) {
        expect(field.id).toMatch(strictCamelCase);
      }
      const html = katex.renderToString(tool.equationTex, {
        displayMode: true,
        throwOnError: true,
        strict: "error",
      });
      expect(html).toContain("katex");
      expect(html).not.toContain("katex-error");
      expect(tool.assumptions.toLowerCase()).toContain("synthetic");
      expect(tool.assumptions.toLowerCase()).toContain("non-operational");
      expect(tool.assumptions.toLowerCase()).toContain("limitations");
      for (const text of [
        tool.title,
        tool.description,
        tool.equation,
        tool.assumptions,
        ...tool.fields.map((field) => field.label),
      ]) {
        expect(text).not.toMatch(rawENotation);
      }
      for (const row of calculate(id)) {
        expect(row.label).not.toMatch(rawENotation);
        expect(row.unit).not.toMatch(rawENotation);
      }
    }
  });

  it("computes two-compartment IV bolus macro constants, AUC, V_ss, C₁(t), and Hill Emax effect with clinical disclaimer", () => {
    const tool = studyTools.find(
      (item) => item.id === "pkpd-two-compartment-emax",
    )!;
    expect(tool.assumptions.toLowerCase()).toContain("not human clinical");

    const res = calculate("pkpd-two-compartment-emax");
    const k10 = 0.25;
    const k12 = 0.5;
    const k21 = 0.2;
    const sumK = k10 + k12 + k21;
    const disc = (k10 - k21) ** 2 + k12 * (k12 + 2 * k10 + 2 * k21);
    const alpha = 0.5 * (sumK + Math.sqrt(disc));
    const beta = (k10 * k21) / alpha;
    const ampA = (10 * (alpha - k21)) / (alpha - beta);
    const ampB = (10 * (k21 - beta)) / (alpha - beta);
    const c6 = ampA * Math.exp(-alpha * 6) + ampB * Math.exp(-beta * 6);
    const e6 = (100 * c6 ** 1.5) / (2.0 ** 1.5 + c6 ** 1.5);

    expect(res[0].value).toBeCloseTo(alpha, 8);
    expect(res[1].value).toBeCloseTo(beta, 8);
    expect(res[2].value).toBeCloseTo(Math.LN2 / beta, 6);
    expect(res[3].value).toBeCloseTo(35, 8);
    expect(res[4].value).toBeCloseTo(40, 8);
    expect(res[5].value).toBeCloseTo(c6, 6);
    expect(res[6].value).toBeCloseTo(e6, 6);

    // At t = 0, C₁(0) = D/V₁ exactly; when C₁(0) = EC₅₀, E(0) = 50% of E_max
    const atZero = calculate("pkpd-two-compartment-emax", {
      timeH: "0",
      ec50MgL: "10",
    });
    expect(atZero[5].value).toBeCloseTo(10, 8);
    expect(atZero[6].value).toBeCloseTo(50, 8);

    // Validation & overflow guards
    expect(() => calculate("pkpd-two-compartment-emax", { clLh: "0" })).toThrow(
      /greater than 0/,
    );
    expect(() =>
      calculate("pkpd-two-compartment-emax", {
        clLh: "1e300",
        v1L: "1e-50",
      }),
    ).toThrow(/numeric range/);
    expect(
      studyToolsForCourse("systems-pharmacology-pkpd-drug-metabolism").map(
        (t) => t.id,
      ),
    ).toEqual(["pkpd-two-compartment-emax"]);
    expect(studyToolsForCourse("pharmacology").map((t) => t.id)).toContain(
      "pkpd-two-compartment-emax",
    );
  });

  it("computes flow cytometry stain index, Ch2 spillover compensation, and droplet Poisson occupancy", () => {
    const res = calculate("flow-cytometry-compensation-poisson");
    const eNeg = Math.exp(-0.1);
    const pOcc = 1 - eNeg;
    const p1 = 0.1 * eNeg;
    const pMulti = pOcc - p1;
    expect(res[0].value).toBeCloseTo(23.2, 8);
    expect(res[1].value).toBeCloseTo(800, 8);
    expect(res[2].value).toBeCloseTo(eNeg * 100, 6);
    expect(res[3].value).toBeCloseTo(p1 * 100, 6);
    expect(res[4].value).toBeCloseTo(pMulti * 100, 6);
    expect(res[5].value).toBeCloseTo((pMulti / pOcc) * 100, 6);
    expect(res[6].value).toBeCloseTo(100000 * p1, 3);

    // Zero loading yields 100% empty, 0% singlet/multiplet/occupied-multiplet; over-spillover yields signed negative Ch2
    const zeroLoad = calculate("flow-cytometry-compensation-poisson", {
      lambda: "0",
      rawCh2: "500",
    });
    expect(zeroLoad[1].value).toBeCloseTo(-1300, 8);
    expect(zeroLoad[2].value).toBe(100);
    expect(zeroLoad[3].value).toBe(0);
    expect(zeroLoad[4].value).toBe(0);
    expect(zeroLoad[5].value).toBe(0);
    expect(zeroLoad[6].value).toBe(0);

    // Small-lambda Taylor branch matches occupied multiplet limit lambda/2 smoothly
    const tinyLoad = calculate("flow-cytometry-compensation-poisson", {
      lambda: "0.00001",
    });
    expect(tinyLoad[5].value).toBeCloseTo(0.0005, 6);

    // Peak singlet loading lambda = 1 gives 100/e % singlets
    const peakSinglets = calculate("flow-cytometry-compensation-poisson", {
      lambda: "1",
    });
    expect(peakSinglets[3].value).toBeCloseTo(100 * Math.exp(-1), 6);

    expect(() =>
      calculate("flow-cytometry-compensation-poisson", {
        spilloverFrac: "1.2",
      }),
    ).toThrow(/at most 1/);
    expect(
      studyToolsForCourse("flow-cytometry-single-cell-spatial-omics").map(
        (t) => t.id,
      ),
    ).toEqual(["flow-cytometry-compensation-poisson"]);
    expect(studyToolsForCourse("immunology").map((t) => t.id)).toContain(
      "flow-cytometry-compensation-poisson",
    );
  });

  it("computes RTOS RMS/EDF utilization, Liu–Layland bound, exact RTA R₁/R₂, and ring-buffer overrun headroom", () => {
    const res = calculate("rtos-rms-edf-schedulability-jitter");
    expect(res).toHaveLength(7);
    expect(res[0].value).toBeCloseTo(59, 8);
    expect(res[1].value).toBeCloseTo(3 * (2 ** (1 / 3) - 1) * 100, 6);
    expect(res[2].value).toBeCloseTo(41, 8);
    expect(res[3].value).toBeCloseTo(3, 8);
    expect(res[4].value).toBeCloseTo(8, 8);
    expect(res[5].value).toBeCloseTo(40, 8);
    expect(res[6].value).toBeCloseTo(1.6, 8);

    // Multi-preemption exact RTA: C1=4, T1=10, C2=8 -> R2 = 8 + ceil(8/6)*4 = 16 ms
    const multiPreempt = calculate("rtos-rms-edf-schedulability-jitter", {
      c1Ms: "4",
      c2Ms: "8",
    });
    expect(multiPreempt[4].value).toBeCloseTo(16, 8);

    // Exact integer boundary: C1=4, T1=10, C2=6 -> slack1=6 -> 1 preemption, R2=10 ms (no spurious ceiling jump)
    const exactBoundary = calculate("rtos-rms-edf-schedulability-jitter", {
      c1Ms: "4",
      c2Ms: "6",
    });
    expect(exactBoundary[4].value).toBeCloseTo(10, 8);

    // Sustainable drain (burst <= drain) omits overrun headroom row and gives negative/zero net fill rate
    const sustainable = calculate("rtos-rms-edf-schedulability-jitter", {
      burstRateFps: "60",
      drainRateFps: "80",
      taskCount: "1",
    });
    expect(sustainable).toHaveLength(6);
    expect(sustainable[1].value).toBeCloseTo(100, 8);
    expect(sustainable[5].value).toBeCloseTo(-20, 8);

    // Guards: non-integer taskCount, out-of-order periods, C1 >= T1
    expect(() =>
      calculate("rtos-rms-edf-schedulability-jitter", { taskCount: "2.5" }),
    ).toThrow(/integer/);
    expect(() =>
      calculate("rtos-rms-edf-schedulability-jitter", {
        t1Ms: "30",
        t2Ms: "20",
      }),
    ).toThrow(/Rate-Monotonic/);
    expect(() =>
      calculate("rtos-rms-edf-schedulability-jitter", {
        c1Ms: "10",
        t1Ms: "10",
      }),
    ).toThrow(/strictly less than period/);
    expect(
      studyToolsForCourse(
        "operating-systems-realtime-distributed-lab-computing",
      ).map((t) => t.id),
    ).toEqual(["rtos-rms-edf-schedulability-jitter"]);
    expect(studyToolsForCourse("embedded-systems").map((t) => t.id)).toContain(
      "rtos-rms-edf-schedulability-jitter",
    );
  });

  it("computes hydrogel swelling ratio, Canal–Peppas mesh size, DLP cure depth, and power-law bioink wall shear", () => {
    const res = calculate("hydrogel-flory-rehner-bioink-shear");
    const expectedQv = 12.5;
    const expectedXi =
      0.08 ** (-1 / 3) * 0.146 * Math.sqrt((2 * 4 * 4400) / 44);
    const expectedCd = 120 * Math.log(30 / 12);
    const expectedGammaApp = (4 * 5e-9) / (Math.PI * 200e-6 ** 3);
    const expectedGammaTrue = ((3 * 0.45 + 1) / (4 * 0.45)) * expectedGammaApp;
    const expectedTau = 8.0 * expectedGammaTrue ** 0.45;
    const expectedVel = (5e-9 / (Math.PI * 200e-6 ** 2)) * 1e3;

    expect(res[0].value).toBeCloseTo(expectedQv, 8);
    expect(res[1].value).toBeCloseTo(expectedXi, 6);
    expect(res[2].value).toBeCloseTo(expectedCd, 6);
    expect(res[3].value).toBeCloseTo(expectedGammaApp, 5);
    expect(res[4].value).toBeCloseTo(expectedGammaTrue, 5);
    expect(res[5].value).toBeCloseTo(expectedTau, 5);
    expect(res[6].value).toBeCloseTo(expectedVel, 6);

    // Newtonian limit (n = 1): true shear equals apparent shear; below-threshold dose gives zero cure depth
    const newtonian = calculate("hydrogel-flory-rehner-bioink-shear", {
      flowIndexN: "1",
      doseMjCm2: "10",
    });
    expect(newtonian[2].value).toBe(0);
    expect(newtonian[4].value).toBeCloseTo(newtonian[3].value, 8);
    expect(newtonian[5].value).toBeCloseTo(8.0 * newtonian[3].value, 5);

    // Dose E = e * E_c yields cure depth C_d = D_p exactly
    const oneDp = calculate("hydrogel-flory-rehner-bioink-shear", {
      doseMjCm2: String(12 * Math.E),
    });
    expect(oneDp[2].value).toBeCloseTo(120, 6);

    expect(() =>
      calculate("hydrogel-flory-rehner-bioink-shear", { v2s: "1.2" }),
    ).toThrow(/at most 1/);
    expect(() =>
      calculate("hydrogel-flory-rehner-bioink-shear", { flowIndexN: "2.5" }),
    ).toThrow(/at most 2/);
    expect(
      studyToolsForCourse(
        "polymer-science-hydrogels-biofabrication-3d-printing",
      ).map((t) => t.id),
    ).toEqual(["hydrogel-flory-rehner-bioink-shear"]);
    expect(studyToolsForCourse("biomaterials").map((t) => t.id)).toContain(
      "hydrogel-flory-rehner-bioink-shear",
    );
  });

  it("splits autonomous-labs into autonomous-robotics and autonomous-computing lazy chunks (9 total chunks) with full catalog coverage", async () => {
    clearStudyToolChunkCache();
    expect(studyToolChunkForTool("workspace-overlap")).toBe(
      "autonomous-robotics",
    );
    expect(studyToolChunkForTool("control-lqr-kalman-mpc-horizon")).toBe(
      "autonomous-robotics",
    );
    expect(studyToolChunkForTool("adc-quantization-nyquist")).toBe(
      "autonomous-computing",
    );
    expect(studyToolChunkForTool("rtos-rms-edf-schedulability-jitter")).toBe(
      "autonomous-computing",
    );
    expect(studyToolChunkModuleName("autonomous-robotics")).toBe(
      "autonomousRoboticsTools",
    );
    expect(studyToolChunkModuleName("autonomous-computing")).toBe(
      "autonomousComputingTools",
    );

    const uniqueChunks = new Set(studyToolCatalog.map((meta) => meta.chunk));
    expect(uniqueChunks.size).toBe(9);

    // Loading autonomous-robotics must NOT load autonomous-computing
    const roboticsMod = await loadStudyToolChunkForTool("workspace-overlap");
    expect(roboticsMod.specs).toHaveLength(9);
    expect(
      getCachedStudyToolChunkForTool("control-lqr-kalman-mpc-horizon"),
    ).toBe(roboticsMod);
    expect(
      getCachedStudyToolChunkForTool("rtos-rms-edf-schedulability-jitter"),
    ).toBeNull();

    // Loading autonomous-computing caches its 8 tools independently
    const computingMod = await loadStudyToolChunkForTool(
      "rtos-rms-edf-schedulability-jitter",
    );
    expect(computingMod.specs).toHaveLength(8);
    expect(getCachedStudyToolChunkForTool("adc-quantization-nyquist")).toBe(
      computingMod,
    );

    // Both autonomous submodules cover all 16 autonomous-labs tools with zero duplicates
    const autoIds = [...roboticsMod.specs, ...computingMod.specs].map(
      (s) => s.id,
    );
    expect(autoIds).toHaveLength(17);
    expect(new Set(autoIds).size).toBe(17);
    expect(new Set(autoIds)).toEqual(
      new Set(
        studyToolCatalog
          .filter((m) => m.category === "autonomous-labs")
          .map((m) => m.id),
      ),
    );
    for (const [mod, id] of [
      [roboticsMod, "control-lqr-kalman-mpc-horizon"],
      [computingMod, "rtos-rms-edf-schedulability-jitter"],
    ] as const) {
      const tool = mod.specs.find((s) => s.id === id)!;
      const input = Object.fromEntries(
        [...tool.fields, ...(tool.controls ?? [])].map((f) => [
          f.id,
          f.initial,
        ]),
      );
      const chunkResult = mod.calculate(tool, input);
      expect(chunkResult.length).toBeGreaterThan(0);
      expect(chunkResult).toEqual(calculateStudyTool(tool, input));
      expect(mod.buildCurve(tool, input)).not.toBeNull();
    }
  });
});

describe("Wave 22 study tools: uncertainty propagation, bioreactor oxygen transfer, servo sizing & PV autonomy", () => {
  const wave22Ids: StudyToolId[] = [
    "uncertainty-propagation-sigfigs",
    "bioreactor-kla-otr",
    "servo-actuator-torque-inertia",
    "pv-array-battery-autonomy",
  ];

  it("registers 4 new tools with catalog metadata, equations and chunk assignments", () => {
    expect(studyToolCatalog).toHaveLength(91);
    expect(Object.keys(STUDY_TOOL_EQUATIONS)).toHaveLength(91);
    const expectedChunks: Record<string, string> = {
      "uncertainty-propagation-sigfigs": "foundational-math-physics",
      "bioreactor-kla-otr": "regenerative-delivery-tissue",
      "servo-actuator-torque-inertia": "autonomous-robotics",
      "pv-array-battery-autonomy": "facilities-radiation-energy",
    };
    const expectedCategories: Record<string, string> = {
      "uncertainty-propagation-sigfigs": "foundational",
      "bioreactor-kla-otr": "regenerative",
      "servo-actuator-torque-inertia": "autonomous-labs",
      "pv-array-battery-autonomy": "facilities-nuclear",
    };
    for (const id of wave22Ids) {
      const meta = studyToolCatalog.find((item) => item.id === id)!;
      expect(meta).toBeDefined();
      expect(meta.chunk).toBe(expectedChunks[id]);
      expect(meta.category).toBe(expectedCategories[id]);
      expect(studyToolChunkForTool(id)).toBe(meta.chunk);
      expect(meta.courseIds.length).toBeGreaterThan(0);
      expect(STUDY_TOOL_EQUATIONS[id].length).toBeGreaterThan(0);
    }
  });

  it("uses camelCase fields, strict KaTeX and synthetic/limitations copy for all 4 Wave 22 tools", () => {
    const rawENotation = /\b\d+(?:\.\d+)?e[+-]?\d+\b/i;
    const strictCamelCase = /^[a-z][a-zA-Z0-9]*$/;
    for (const id of wave22Ids) {
      const tool = studyTools.find((item) => item.id === id)!;
      expect(STUDY_TOOL_EQUATIONS[id]).toBe(tool.equation);
      for (const field of tool.fields) {
        expect(field.id).toMatch(strictCamelCase);
      }
      const html = katex.renderToString(tool.equationTex, {
        displayMode: true,
        throwOnError: true,
        strict: "error",
      });
      expect(html).toContain("katex");
      expect(html).not.toContain("katex-error");
      expect(tool.assumptions.toLowerCase()).toContain("synthetic");
      expect(tool.assumptions.toLowerCase()).toContain("non-operational");
      expect(tool.assumptions.toLowerCase()).toContain("limitations");
      for (const text of [
        tool.title,
        tool.description,
        tool.equation,
        tool.assumptions,
        ...tool.fields.map((field) => field.label),
      ]) {
        expect(text).not.toMatch(rawENotation);
      }
      for (const row of calculate(id)) {
        expect(row.label).not.toMatch(rawENotation);
        expect(row.unit).not.toMatch(rawENotation);
      }
    }
  });

  it("propagates power-law uncertainty, reports variance shares and guards overflow", () => {
    const res = calculate("uncertainty-propagation-sigfigs");
    const q = 34.2 ** 2 * Math.sqrt(1.8);
    const relSqA = ((2 * 0.3) / 34.2) ** 2;
    const relSqB = ((0.5 * 0.05) / 1.8) ** 2;
    const rel = Math.sqrt(relSqA + relSqB);
    expect(res[0].value).toBeCloseTo(q, 8);
    expect(res[1].value).toBeCloseTo(rel * 100, 8);
    expect(res[2].value).toBeCloseTo(q * rel, 8);
    expect(res[3].value).toBeCloseTo(2 * q * rel, 8);
    expect(res[4].value).toBeCloseTo((relSqA / (relSqA + relSqB)) * 100, 8);
    expect(res[5].value).toBeCloseTo((relSqB / (relSqA + relSqB)) * 100, 8);
    expect(res[4].value + res[5].value).toBeCloseTo(100, 8);

    // Exact inputs give a zero combined uncertainty and no variance shares
    const exact = calculate("uncertainty-propagation-sigfigs", {
      absUncA: "0",
      absUncB: "0",
    });
    expect(exact[1].value).toBe(0);
    expect(exact[2].value).toBe(0);
    expect(exact[4].value).toBe(0);
    expect(exact[5].value).toBe(0);

    // Inverse exponent n = -1 inverts the quantity
    const inverse = calculate("uncertainty-propagation-sigfigs", {
      exponentA: "-1",
    });
    expect(inverse[0].value).toBeCloseTo(Math.sqrt(1.8) / 34.2, 10);

    // Only input B varies when its uncertainty is the sole source
    const bOnly = calculate("uncertainty-propagation-sigfigs", {
      absUncA: "0",
    });
    expect(bOnly[4].value).toBe(0);
    expect(bOnly[5].value).toBeCloseTo(100, 8);

    expect(() =>
      calculate("uncertainty-propagation-sigfigs", {
        valueA: "1e300",
        exponentA: "3",
      }),
    ).toThrow(/numeric range/);
  });

  it("balances Van ’t Riet kLa oxygen transfer against cell oxygen uptake", () => {
    const res = calculate("bioreactor-kla-otr");
    const klaS = 0.026 * 1000 ** 0.4 * 0.01 ** 0.5;
    const driving = 0.2 - 0.04;
    const otr = klaS * 3600 * driving;
    const our = 6 * 4;
    expect(res[0].value).toBeCloseTo(klaS, 10);
    expect(res[1].value).toBeCloseTo(klaS * 3600, 8);
    expect(res[2].value).toBeCloseTo(otr, 8);
    expect(res[3].value).toBeCloseTo(our, 8);
    expect(res[4].value).toBeCloseTo(otr / our, 8);
    expect(res[5].value).toBeCloseTo(otr / 6, 8);
    const pCrit = (our / 3600 / driving / 0.026 / 0.1) ** (1 / 0.4);
    expect(res[6].value).toBeCloseTo(pCrit, 6);

    // More agitation raises kLa and closes a transfer deficit
    const boosted = calculate("bioreactor-kla-otr", {
      powerPerVolume: String(pCrit),
    });
    expect(boosted[4].value).toBeCloseTo(1, 6);

    // Saturated broth leaves no driving force
    expect(() =>
      calculate("bioreactor-kla-otr", { dissolvedConc: "0.25" }),
    ).toThrow(/below the saturation/);
    expect(() =>
      calculate("bioreactor-kla-otr", { exponentPower: "0.01" }),
    ).toThrow(/at least 0.05/);
    expect(studyToolsForCourse("bioreactors").map((t) => t.id)).toContain(
      "bioreactor-kla-otr",
    );
  });

  it("sizes servo peak, cruise, deceleration and RMS torque with reflected inertia", () => {
    const res = calculate("servo-actuator-torque-inertia");
    const omega = (300 * 2 * Math.PI) / 60;
    const alpha = omega / 0.2;
    const scale = 50 * 0.9;
    const tAcc = (0.02 * alpha + 2) / scale;
    const tCruise = 2 / scale;
    const tDec = (2 - 0.02 * alpha) / scale;
    const cycle = 2 * 0.2 + 0.8 + 0.5;
    const tRms = Math.sqrt(
      (tAcc ** 2 * 0.2 + tCruise ** 2 * 0.8 + tDec ** 2 * 0.2) / cycle,
    );
    expect(res[0].value).toBeCloseTo(0.02 / 50 ** 2, 12);
    expect(res[1].value).toBeCloseTo(0.02 / 50 ** 2 / 0.0002, 10);
    expect(res[2].value).toBeCloseTo(10, 10);
    expect(res[3].value).toBeCloseTo(tAcc, 10);
    expect(res[4].value).toBeCloseTo(tCruise, 10);
    expect(res[5].value).toBeCloseTo(tDec, 10);
    expect(res[6].value).toBeCloseTo(tRms, 10);
    expect(res[7].value).toBeCloseTo(300 * 50, 8);
    expect(res[5].value).toBeLessThan(0);

    // Inertia-matched gearbox ratio N_opt = 10 halves reflected inertia relative to the 50:1 design
    const matched = calculate("servo-actuator-torque-inertia", {
      gearRatio: "10",
    });
    expect(matched[1].value).toBeCloseTo(1, 10);

    expect(() =>
      calculate("servo-actuator-torque-inertia", { gearEfficiency: "0" }),
    ).toThrow(/at least 0.05/);
    expect(
      studyToolsForCourse("robotics-mechatronics").map((t) => t.id),
    ).toContain("servo-actuator-torque-inertia");
  });

  it("computes PV daily yield, usable battery energy and standalone autonomy days", () => {
    const res = calculate("pv-array-battery-autonomy");
    expect(res[0].value).toBeCloseTo(5 * 4.5 * 0.8, 10);
    expect(res[1].value).toBeCloseTo(5 * 4.5 * 0.8 - 12, 10);
    expect(res[2].value).toBeCloseTo(20 * 0.8 * 0.9, 10);
    expect(res[3].value).toBeCloseTo((20 * 0.8 * 0.9) / 12, 10);
    expect(res[4].value).toBeCloseTo((5 * 4.5 * 0.8) / 12, 10);
    expect(res[5].value).toBeCloseTo(12 / (4.5 * 0.8), 10);
    expect(res[6].value).toBeCloseTo(5 * 4.5 * 0.8 * 365, 8);

    const noBattery = calculate("pv-array-battery-autonomy", {
      batteryKwh: "0",
    });
    expect(noBattery[2].value).toBe(0);
    expect(noBattery[3].value).toBe(0);

    expect(() =>
      calculate("pv-array-battery-autonomy", { derateFactor: "1.5" }),
    ).toThrow(/at most 1/);
    expect(
      studyToolsForCourse("power-systems-lab-energy").map((t) => t.id),
    ).toContain("pv-array-battery-autonomy");
  });

  it("builds the default curve for every Wave 22 tool and splits facilities-nuclear into three lazy chunks", async () => {
    clearStudyToolChunkCache();
    for (const id of wave22Ids) {
      const tool = studyTools.find((item) => item.id === id)!;
      const input = Object.fromEntries(
        [...tool.fields, ...(tool.controls ?? [])].map((field) => [
          field.id,
          field.initial,
        ]),
      );
      expect(buildStudyToolCurve(tool, input)).not.toBeNull();
    }

    expect(studyToolChunkModuleName("facilities-nuclear-reactor")).toBe(
      "facilitiesNuclearReactorTools",
    );
    expect(studyToolChunkModuleName("facilities-radiation-energy")).toBe(
      "facilitiesRadiationEnergyTools",
    );
    const reactorMod = await loadStudyToolChunkForTool("reactor-six-factor");
    const radiationMod = await loadStudyToolChunkForTool(
      "pv-array-battery-autonomy",
    );
    expect(reactorMod.specs).toHaveLength(8);
    expect(radiationMod.specs).toHaveLength(7);
    expect(getCachedStudyToolChunkForTool("pv-array-battery-autonomy")).toBe(
      radiationMod,
    );
    expect(getCachedStudyToolChunkForTool("reactor-six-factor")).toBe(
      reactorMod,
    );
    expect(
      new Set([...reactorMod.specs, ...radiationMod.specs].map((s) => s.id))
        .size,
    ).toBe(15);
  });
});
