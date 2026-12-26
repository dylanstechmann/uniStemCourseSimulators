import { readdirSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";
import {
  benchCatalog,
  benchCategories,
  benchCategoryForProtocol,
  benchProtocolsForCourse,
} from "./benchCatalog";

type ProtocolDiskJson = {
  id: string;
  title: string;
};

describe("benchCatalog parity with content/bench/protocols", () => {
  it("matches every protocol JSON id and title 1:1 with content/bench/protocols/*.json", () => {
    const protocolsDir = resolve(process.cwd(), "../content/bench/protocols");
    const jsonFiles = readdirSync(protocolsDir)
      .filter((name) => name.endsWith(".json"))
      .sort();

    const diskProtocols = jsonFiles.map((fileName) => {
      const parsed = JSON.parse(
        readFileSync(resolve(protocolsDir, fileName), "utf8"),
      ) as ProtocolDiskJson;
      return { id: parsed.id, title: parsed.title };
    });

    expect(benchCatalog).toHaveLength(41);
    expect(benchCatalog).toHaveLength(diskProtocols.length);

    const diskById = new Map(
      diskProtocols.map((item) => [item.id, item.title]),
    );
    const catalogById = new Map(
      benchCatalog.map((item) => [item.id, item.title]),
    );

    expect(catalogById.size).toBe(benchCatalog.length);
    for (const [id, title] of diskById) {
      expect(catalogById.get(id)).toBe(title);
    }
    for (const [id, title] of catalogById) {
      expect(diskById.get(id)).toBe(title);
    }
  });

  it("classifies semiconductor MOSFET triage under automation-electronics-biofab and preserves valid categories", () => {
    const validCategories = new Set(benchCategories.map((c) => c.id));
    for (const item of benchCatalog) {
      expect(validCategories.has(item.category)).toBe(true);
      expect(item.courseIds.length).toBeGreaterThan(0);
    }

    expect(
      benchCategoryForProtocol("semiconductor-mosfet-iv-and-photodiode-triage"),
    ).toBe("automation-electronics-biofab");
    expect(
      benchProtocolsForCourse(
        "semiconductor-devices-photonics-microfabrication",
      ).map((item) => item.id),
    ).toContain("semiconductor-mosfet-iv-and-photodiode-triage");

    expect(
      benchCategoryForProtocol(
        "power-converter-buck-thermal-and-gate-drive-triage",
      ),
    ).toBe("automation-electronics-biofab");
    expect(
      benchProtocolsForCourse("power-electronics-motor-drives-actuation").map(
        (item) => item.id,
      ),
    ).toContain("power-converter-buck-thermal-and-gate-drive-triage");

    expect(
      benchCategoryForProtocol("biomedical-imaging-phantom-ct-mri-snr-triage"),
    ).toBe("core-science");
    expect(
      benchProtocolsForCourse(
        "biomedical-imaging-medical-physics-diagnostics",
      ).map((item) => item.id),
    ).toContain("biomedical-imaging-phantom-ct-mri-snr-triage");

    expect(
      benchProtocolsForCourse(
        "chemical-reaction-engineering-catalysis-separations",
      ).map((item) => item.id),
    ).toEqual(
      expect.arrayContaining([
        "hplc-van-deemter-and-column-triage",
        "bioreactor-dissolved-oxygen-cascade",
      ]),
    );
    expect(
      benchProtocolsForCourse("epigenetics-multiomics-aging-biomarkers").map(
        (item) => item.id,
      ),
    ).toEqual(
      expect.arrayContaining([
        "ddpcr-vector-titer-and-contamination-triage",
        "experimental-design-and-governance-audit-triage",
      ]),
    );
  });

  it("references only existing disk course directories and covers every authored course", () => {
    const coursesDir = resolve(process.cwd(), "../content/courses");
    const diskCourses = new Set(
      readdirSync(coursesDir, { withFileTypes: true })
        .filter((entry) => entry.isDirectory())
        .map((entry) => entry.name),
    );
    expect(diskCourses.size).toBe(98);

    const coveredCourses = new Set<string>();
    for (const item of benchCatalog) {
      for (const courseId of item.courseIds) {
        expect(diskCourses.has(courseId)).toBe(true);
        coveredCourses.add(courseId);
      }
    }
    expect(coveredCourses.size).toBe(diskCourses.size);
  });
});
