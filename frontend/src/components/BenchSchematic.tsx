import { useId } from "react";
import type { BenchRun } from "../types";
import {
  buildBioprinterView,
  buildBioreactorView,
  buildLiquidHandlerView,
  buildOpAmpView,
  buildShieldingView,
} from "./benchSchematics/hardwareViews";
import { SCHEMATIC_PROTOCOLS } from "./benchSchematics/registry";
import type { SchematicView } from "./benchSchematics/shared";
import {
  buildDdpcrView,
  buildEmbeddedPidView,
  buildHplcView,
  buildTensileRosetteView,
  buildThermalHydraulicsView,
} from "./benchSchematics/wave7EngineeringViews";
import {
  buildAutoclaveView,
  buildBscSpillView,
  buildHemocytometerView,
  buildHpscMaintenanceView,
  buildPipetteView,
  buildSerialDilutionView,
} from "./benchSchematics/wetLabViews";

export { SCHEMATIC_PROTOCOLS };

const VIEW_BUILDERS: Record<string, (run: BenchRun) => SchematicView> = {
  "synthetic-radiation-shielding-interlock-audit": buildShieldingView,
  "electronic-bench-power-and-opamp-triage": buildOpAmpView,
  "bioreactor-dissolved-oxygen-cascade": buildBioreactorView,
  "scaffold-bioprinting-rheology-and-crosslink-check": buildBioprinterView,
  "autonomous-liquid-handler-calibration": buildLiquidHandlerView,
  "hplc-van-deemter-and-column-triage": buildHplcView,
  "ddpcr-vector-titer-and-contamination-triage": buildDdpcrView,
  "tensile-and-rosette-strain-gauge-triage": buildTensileRosetteView,
  "thermal-hydraulics-loop-and-dnb-margin-triage": buildThermalHydraulicsView,
  "embedded-pid-and-adc-aliasing-triage": buildEmbeddedPidView,
  "class-ii-bsc-session-with-spill": buildBscSpillView,
  "autoclave-waste-load-validation": buildAutoclaveView,
  "micropipette-gravimetric-verification": buildPipetteView,
  "decimal-dilution-aerobic-plate-count": buildSerialDilutionView,
  "hemocytometer-cell-count-viability": buildHemocytometerView,
  "maintain-an-hpsc-culture-without-spontaneous-differentiation":
    buildHpscMaintenanceView,
};

export default function BenchSchematic({ run }: { run: BenchRun }) {
  const uid = useId();
  const headingId = `bench-schematic-heading-${uid}`;
  const svgTitleId = `bench-schematic-title-${uid}`;

  const builder = VIEW_BUILDERS[run.protocol_id];
  if (!builder) return null;

  const { heading, caption, badges, svg } = builder(run);

  return (
    <section className="card bench-schematic" aria-labelledby={headingId}>
      <div className="bench-schematic-header">
        <h3 id={headingId}>{heading}</h3>
        <span className="muted">Derived from visible bench state</span>
      </div>
      <svg
        className="bench-schematic-svg"
        viewBox="0 0 640 220"
        role="img"
        aria-labelledby={svgTitleId}
      >
        <title id={svgTitleId}>{heading}</title>
        <rect
          x="1"
          y="1"
          width="638"
          height="218"
          rx="8"
          fill="#fbfdfb"
          stroke="#d9e3d9"
        />
        {svg}
      </svg>
      {badges.length > 0 && (
        <ul
          className="schematic-badges"
          role="list"
          aria-label="Schematic status indicators"
        >
          {badges.map((badge) => (
            <li
              key={badge.label}
              className="schematic-badge"
              data-state={badge.state}
            >
              {badge.label}
            </li>
          ))}
        </ul>
      )}
      <p className="muted schematic-caption">{caption}</p>
    </section>
  );
}
