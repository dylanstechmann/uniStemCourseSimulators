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
  });
});
