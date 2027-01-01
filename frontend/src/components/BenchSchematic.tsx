import { Suspense, useId, type ComponentType } from "react";
import { retryableLazy } from "../retryableLazy";
import type { BenchRun } from "../types";
import {
  SCHEMATIC_GROUP_BY_PROTOCOL,
  SCHEMATIC_PROTOCOLS,
  type SchematicGroup,
} from "./benchSchematics/registry";
import type { SchematicView } from "./benchSchematics/shared";

export { SCHEMATIC_PROTOCOLS };

type BuilderMap = Record<string, (run: BenchRun) => SchematicView>;

function SchematicFrame({ view }: { view: SchematicView }) {
  const uid = useId();
  const headingId = `bench-schematic-heading-${uid}`;
  const svgTitleId = `bench-schematic-title-${uid}`;
  const { heading, caption, badges, svg } = view;

  return (
    <section className="card bench-schematic" aria-labelledby={headingId}>
      <div className="bench-schematic-header">
        <h3 id={headingId}>{heading}</h3>
        <span className="muted">Derived from visible bench state</span>
      </div>
      <svg
        className="bench-schematic-svg"
        width={640}
        height={220}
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
          fill="var(--graph-bg)"
          stroke="var(--graph-border)"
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

function makeGroupComponent(
  builders: BuilderMap,
): ComponentType<{ run: BenchRun }> {
  return function GroupSchematic({ run }: { run: BenchRun }) {
    const builder = builders[run.protocol_id];
    if (!builder) return null;
    return <SchematicFrame view={builder(run)} />;
  };
}

const HardwareSchematic = retryableLazy(async () => {
  const mod = await import("./benchSchematics/hardwareViews");
  return {
    default: makeGroupComponent({
      "synthetic-radiation-shielding-interlock-audit": mod.buildShieldingView,
      "gamma-spectroscopy-mca-deadtime-triage": mod.buildGammaMcaView,
      "electronic-bench-power-and-opamp-triage": mod.buildOpAmpView,
      "bioreactor-dissolved-oxygen-cascade": mod.buildBioreactorView,
      "scaffold-bioprinting-rheology-and-crosslink-check":
        mod.buildBioprinterView,
      "autonomous-liquid-handler-calibration": mod.buildLiquidHandlerView,
    }),
  };
});

const Wave7EngineeringSchematic = retryableLazy(async () => {
  const mod = await import("./benchSchematics/wave7EngineeringViews");
  return {
    default: makeGroupComponent({
      "hplc-van-deemter-and-column-triage": mod.buildHplcView,
      "ddpcr-vector-titer-and-contamination-triage": mod.buildDdpcrView,
      "tensile-and-rosette-strain-gauge-triage": mod.buildTensileRosetteView,
      "thermal-hydraulics-loop-and-dnb-margin-triage":
        mod.buildThermalHydraulicsView,
      "embedded-pid-and-adc-aliasing-triage": mod.buildEmbeddedPidView,
    }),
  };
});

const WetLabCoreSchematic = retryableLazy(async () => {
  const mod = await import("./benchSchematics/wetLabCoreViews");
  return {
    default: makeGroupComponent({
      "class-ii-bsc-session-with-spill": mod.buildBscSpillView,
      "autoclave-waste-load-validation": mod.buildAutoclaveView,
      "micropipette-gravimetric-verification": mod.buildPipetteView,
      "decimal-dilution-aerobic-plate-count": mod.buildSerialDilutionView,
      "hemocytometer-cell-count-viability": mod.buildHemocytometerView,
      "maintain-an-hpsc-culture-without-spontaneous-differentiation":
        mod.buildHpscMaintenanceView,
    }),
  };
});

const WetLabCultureSchematic = retryableLazy(async () => {
  const mod = await import("./benchSchematics/wetLabCultureViews");
  return {
    default: makeGroupComponent({
      "aseptic-medium-change-with-hidden-contamination":
        mod.buildAsepticChangeView,
      "diagnose-a-contaminated-culture-from-clues":
        mod.buildCultureDiagnosisView,
      "exposure-incident-first-response": mod.buildExposureResponseView,
      "filter-sterilize-and-qc-a-supplemented-medium": mod.buildMediaPrepView,
      "freeze-and-thaw-with-viability-outcomes": mod.buildCryopreservationView,
      "passage-an-adherent-line-to-a-target-density": mod.buildPassagingView,
    }),
  };
});

const Wave9EngineeringSchematic = retryableLazy(async () => {
  const mod = await import("./benchSchematics/wave9EngineeringViews");
  return {
    default: makeGroupComponent({
      "dls-nanoparticle-sizing-and-dlvo-triage": mod.buildDlsColloidView,
      "elisa-standard-curve-and-hook-effect-triage": mod.buildElisaAssayView,
      "concrete-cylinder-compression-and-rebar-qa-triage":
        mod.buildConcreteRebarView,
      "microgrid-inverter-sync-and-relay-triage": mod.buildMicrogridRelayView,
      "enzyme-kinetics-and-uv-vis-unknown-triage": mod.buildEnzymeUvVisView,
    }),
  };
});

const Wave10CoreScienceSchematic = retryableLazy(async () => {
  const mod = await import("./benchSchematics/wave10CoreScienceViews");
  return {
    default: makeGroupComponent({
      "bomb-calorimetry-and-gas-kinetics-triage": mod.buildCalorimetryGasView,
      "pendulum-gyro-and-forced-oscillator-triage":
        mod.buildForcedOscillatorView,
      "numerical-ode-stability-and-conditioning-triage":
        mod.buildNumericalSolverView,
      "experimental-design-and-governance-audit-triage":
        mod.buildExperimentalAuditView,
    }),
  };
});

const Wave15OpticsMicrofluidicsSchematic = retryableLazy(async () => {
  const mod = await import("./benchSchematics/wave15OpticsMicrofluidicsViews");
  return {
    default: makeGroupComponent({
      "fluorescence-microscope-alignment-and-snr-triage":
        mod.buildFluorescenceMicroscopeView,
      "microfluidic-droplet-chip-and-bubble-triage":
        mod.buildMicrofluidicDropletView,
      "afm-indentation-and-cell-traction-triage":
        mod.buildAfmMechanobiologyView,
    }),
  };
});

const Wave16HardwareEnergySchematic = retryableLazy(async () => {
  const mod = await import("./benchSchematics/wave16HardwareEnergyViews");
  return {
    default: makeGroupComponent({
      "battery-eis-and-capacity-fade-triage": mod.buildBatteryEisCapacityView,
      "cleanroom-hepa-pressure-cascade-triage":
        mod.buildCleanroomHepaCascadeView,
    }),
  };
});

const Wave17MicrosystemsWaterSchematic = retryableLazy(async () => {
  const mod = await import("./benchSchematics/wave17MicrosystemsWaterViews");
  return {
    default: makeGroupComponent({
      "semiconductor-mosfet-iv-and-photodiode-triage":
        mod.buildSemiconductorMosfetPhotodiodeView,
      "water-ro-membrane-fouling-and-uv-triage": mod.buildWaterRoUvTriageView,
    }),
  };
});

const Wave18PowerImagingSchematic = retryableLazy(async () => {
  const mod = await import("./benchSchematics/wave18PowerImagingViews");
  return {
    default: makeGroupComponent({
      "power-converter-buck-thermal-and-gate-drive-triage":
        mod.buildPowerConverterBuckView,
      "biomedical-imaging-phantom-ct-mri-snr-triage":
        mod.buildBiomedicalImagingPhantomView,
    }),
  };
});

const Wave19AnalyticalControlSchematic = retryableLazy(async () => {
  const mod = await import("./benchSchematics/wave19AnalyticalControlViews");
  return {
    default: makeGroupComponent({
      "catalytic-packed-bed-rtd-and-selectivity-triage":
        mod.buildCatalyticPackedBedView,
      "mass-spec-esi-tuning-and-mass-calibration-triage":
        mod.buildMassSpecEsiView,
      "robotics-kalman-imu-and-compliance-triage":
        mod.buildRoboticsKalmanComplianceView,
    }),
  };
});

const Wave20FrontierHardwareSchematic = retryableLazy(async () => {
  const mod = await import("./benchSchematics/wave20FrontierHardwareViews");
  return {
    default: makeGroupComponent({
      "cryopreservation-vitrification-and-warming-triage":
        mod.buildCryopreservationVitrificationView,
      "uhv-pumpdown-rga-leak-and-cryostat-triage": mod.buildUhvRgaCryostatView,
      "rf-vna-s11-matching-and-emi-triage": mod.buildRfVnaEmiView,
    }),
  };
});

const Wave21FrontierLabsSchematic = retryableLazy(async () => {
  const mod = await import("./benchSchematics/wave21FrontierLabsViews");
  return {
    default: makeGroupComponent({
      "flow-cytometry-facs-compensation-and-gating-triage":
        mod.buildFlowCytometryFacsView,
      "hydrogel-dlp-bioprinter-cure-depth-and-shear-triage":
        mod.buildHydrogelDlpBioprinterView,
      "rtos-can-bus-watchdog-and-jitter-triage": mod.buildRtosCanWatchdogView,
    }),
  };
});

const Wave22ProteinEditingSchematic = retryableLazy(async () => {
  const mod = await import("./benchSchematics/wave22ProteinEditingViews");
  return {
    default: makeGroupComponent({
      "recombinant-protein-purification-and-sds-page-purity-triage":
        mod.buildProteinPurificationView,
      "crispr-rnp-electroporation-editing-efficiency-triage":
        mod.buildCrisprRnpView,
    }),
  };
});

const Wave22CellTherapySchematic = retryableLazy(async () => {
  const mod = await import("./benchSchematics/wave22CellTherapyViews");
  return {
    default: makeGroupComponent({
      "car-t-cell-therapy-manufacturing-release-triage":
        mod.buildCellTherapyManufacturingView,
    }),
  };
});

const GROUP_COMPONENTS: Record<
  SchematicGroup,
  ComponentType<{ run: BenchRun }>
> = {
  hardware: HardwareSchematic,
  "wave7-engineering": Wave7EngineeringSchematic,
  "wetlab-core": WetLabCoreSchematic,
  "wetlab-culture": WetLabCultureSchematic,
  "wave9-engineering": Wave9EngineeringSchematic,
  "wave10-core-science": Wave10CoreScienceSchematic,
  "wave15-optics-microfluidics": Wave15OpticsMicrofluidicsSchematic,
  "wave16-hardware-energy": Wave16HardwareEnergySchematic,
  "wave17-microsystems-water": Wave17MicrosystemsWaterSchematic,
  "wave18-power-imaging": Wave18PowerImagingSchematic,
  "wave19-analytical-control": Wave19AnalyticalControlSchematic,
  "wave20-frontier-hardware": Wave20FrontierHardwareSchematic,
  "wave21-frontier-labs": Wave21FrontierLabsSchematic,
  "wave22-protein-editing": Wave22ProteinEditingSchematic,
  "wave22-cell-therapy": Wave22CellTherapySchematic,
};

export default function BenchSchematic({ run }: { run: BenchRun }) {
  const group = SCHEMATIC_GROUP_BY_PROTOCOL[run.protocol_id];
  if (!group) return null;
  const GroupView = GROUP_COMPONENTS[group];

  return (
    <Suspense
      fallback={
        <section
          className="card bench-schematic bench-schematic-fallback"
          role="status"
        >
          Loading bench schematic…
        </section>
      }
    >
      <GroupView run={run} />
    </Suspense>
  );
}
