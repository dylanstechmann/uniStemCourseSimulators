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

    expect(benchCatalog).toHaveLength(53);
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
        "catalytic-packed-bed-rtd-and-selectivity-triage",
      ]),
    );
    expect(
      benchCategoryForProtocol(
        "catalytic-packed-bed-rtd-and-selectivity-triage",
      ),
    ).toBe("facilities-nuclear");

    expect(
      benchCategoryForProtocol(
        "mass-spec-esi-tuning-and-mass-calibration-triage",
      ),
    ).toBe("core-science");
    expect(
      benchProtocolsForCourse(
        "mass-spectrometry-proteomics-bioanalytical-instrumentation",
      ).map((item) => item.id),
    ).toContain("mass-spec-esi-tuning-and-mass-calibration-triage");
    expect(
      benchProtocolsForCourse(
        "cryobiology-biopreservation-low-temperature-biophysics",
      ).map((item) => item.id),
    ).toEqual(
      expect.arrayContaining([
        "freeze-and-thaw-with-viability-outcomes",
        "mass-spec-esi-tuning-and-mass-calibration-triage",
      ]),
    );
    expect(
      benchProtocolsForCourse(
        "plasma-physics-fusion-vacuum-cryogenic-systems",
      ).map((item) => item.id),
    ).toEqual(
      expect.arrayContaining([
        "mass-spec-esi-tuning-and-mass-calibration-triage",
        "thermal-hydraulics-loop-and-dnb-margin-triage",
      ]),
    );

    expect(
      benchCategoryForProtocol("robotics-kalman-imu-and-compliance-triage"),
    ).toBe("automation-electronics-biofab");
    expect(
      benchProtocolsForCourse(
        "optimal-control-state-estimation-robot-manipulation",
      ).map((item) => item.id),
    ).toContain("robotics-kalman-imu-and-compliance-triage");

    expect(
      benchProtocolsForCourse("epigenetics-multiomics-aging-biomarkers").map(
        (item) => item.id,
      ),
    ).toEqual(
      expect.arrayContaining([
        "ddpcr-vector-titer-and-contamination-triage",
        "experimental-design-and-governance-audit-triage",
        "mass-spec-esi-tuning-and-mass-calibration-triage",
      ]),
    );

    expect(
      benchCategoryForProtocol(
        "cryopreservation-vitrification-and-warming-triage",
      ),
    ).toBe("cell-culture");
    expect(
      benchProtocolsForCourse(
        "quantitative-neuroscience-neural-engineering",
      ).map((item) => item.id),
    ).toContain("cryopreservation-vitrification-and-warming-triage");
    expect(
      benchProtocolsForCourse(
        "cryobiology-biopreservation-low-temperature-biophysics",
      ).map((item) => item.id),
    ).toContain("cryopreservation-vitrification-and-warming-triage");

    expect(
      benchCategoryForProtocol("uhv-pumpdown-rga-leak-and-cryostat-triage"),
    ).toBe("facilities-nuclear");
    expect(
      benchProtocolsForCourse(
        "plasma-physics-fusion-vacuum-cryogenic-systems",
      ).map((item) => item.id),
    ).toContain("uhv-pumpdown-rga-leak-and-cryostat-triage");
    expect(
      benchProtocolsForCourse(
        "computational-mechanics-fem-cfd-multiphysics",
      ).map((item) => item.id),
    ).toContain("uhv-pumpdown-rga-leak-and-cryostat-triage");

    expect(benchCategoryForProtocol("rf-vna-s11-matching-and-emi-triage")).toBe(
      "automation-electronics-biofab",
    );
    expect(
      benchProtocolsForCourse("rf-microwave-electromagnetics-antennas").map(
        (item) => item.id,
      ),
    ).toContain("rf-vna-s11-matching-and-emi-triage");
    expect(
      benchProtocolsForCourse(
        "algorithms-data-structures-scientific-software",
      ).map((item) => item.id),
    ).toContain("rf-vna-s11-matching-and-emi-triage");

    expect(
      benchCategoryForProtocol(
        "flow-cytometry-facs-compensation-and-gating-triage",
      ),
    ).toBe("wet-lab-biosafety");
    expect(
      benchProtocolsForCourse("flow-cytometry-single-cell-spatial-omics").map(
        (item) => item.id,
      ),
    ).toContain("flow-cytometry-facs-compensation-and-gating-triage");

    expect(
      benchCategoryForProtocol(
        "hydrogel-dlp-bioprinter-cure-depth-and-shear-triage",
      ),
    ).toBe("automation-electronics-biofab");
    expect(
      benchProtocolsForCourse(
        "polymer-science-hydrogels-biofabrication-3d-printing",
      ).map((item) => item.id),
    ).toContain("hydrogel-dlp-bioprinter-cure-depth-and-shear-triage");

    expect(
      benchCategoryForProtocol("rtos-can-bus-watchdog-and-jitter-triage"),
    ).toBe("automation-electronics-biofab");
    expect(
      benchProtocolsForCourse(
        "operating-systems-realtime-distributed-lab-computing",
      ).map((item) => item.id),
    ).toContain("rtos-can-bus-watchdog-and-jitter-triage");

    expect(
      benchProtocolsForCourse("systems-pharmacology-pkpd-drug-metabolism").map(
        (item) => item.id,
      ),
    ).toEqual(
      expect.arrayContaining([
        "elisa-standard-curve-and-hook-effect-triage",
        "enzyme-kinetics-and-uv-vis-unknown-triage",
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
    expect(diskCourses.size).toBe(116);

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
