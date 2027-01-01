export type SchematicGroup =
  | "hardware"
  | "wave7-engineering"
  | "wetlab-core"
  | "wetlab-culture"
  | "wave9-engineering"
  | "wave10-core-science"
  | "wave15-optics-microfluidics"
  | "wave16-hardware-energy"
  | "wave17-microsystems-water"
  | "wave18-power-imaging"
  | "wave19-analytical-control"
  | "wave20-frontier-hardware"
  | "wave21-frontier-labs"
  | "wave22-protein-editing"
  | "wave22-cell-therapy";

export const SCHEMATIC_GROUP_BY_PROTOCOL: Record<string, SchematicGroup> = {
  // Wave 4–5 & 14D hardware & engineering schematics (6)
  "synthetic-radiation-shielding-interlock-audit": "hardware",
  "gamma-spectroscopy-mca-deadtime-triage": "hardware",
  "electronic-bench-power-and-opamp-triage": "hardware",
  "bioreactor-dissolved-oxygen-cascade": "hardware",
  "scaffold-bioprinting-rheology-and-crosslink-check": "hardware",
  "autonomous-liquid-handler-calibration": "hardware",
  // Wave 7B engineering & bioanalytical schematics (5)
  "hplc-van-deemter-and-column-triage": "wave7-engineering",
  "ddpcr-vector-titer-and-contamination-triage": "wave7-engineering",
  "tensile-and-rosette-strain-gauge-triage": "wave7-engineering",
  "thermal-hydraulics-loop-and-dnb-margin-triage": "wave7-engineering",
  "embedded-pid-and-adc-aliasing-triage": "wave7-engineering",
  // Wave 7C wet-lab core schematics (6)
  "class-ii-bsc-session-with-spill": "wetlab-core",
  "autoclave-waste-load-validation": "wetlab-core",
  "micropipette-gravimetric-verification": "wetlab-core",
  "decimal-dilution-aerobic-plate-count": "wetlab-core",
  "hemocytometer-cell-count-viability": "wetlab-core",
  "maintain-an-hpsc-culture-without-spontaneous-differentiation": "wetlab-core",
  // Wave 8B wet-lab culture, media & incident-response schematics (6)
  "aseptic-medium-change-with-hidden-contamination": "wetlab-culture",
  "diagnose-a-contaminated-culture-from-clues": "wetlab-culture",
  "exposure-incident-first-response": "wetlab-culture",
  "filter-sterilize-and-qc-a-supplemented-medium": "wetlab-culture",
  "freeze-and-thaw-with-viability-outcomes": "wetlab-culture",
  "passage-an-adherent-line-to-a-target-density": "wetlab-culture",
  // Wave 9B cross-track colloid, immunoassay, structural, microgrid & kinetics schematics (5)
  "dls-nanoparticle-sizing-and-dlvo-triage": "wave9-engineering",
  "elisa-standard-curve-and-hook-effect-triage": "wave9-engineering",
  "concrete-cylinder-compression-and-rebar-qa-triage": "wave9-engineering",
  "microgrid-inverter-sync-and-relay-triage": "wave9-engineering",
  "enzyme-kinetics-and-uv-vis-unknown-triage": "wave9-engineering",
  // Wave 10A core science, mechanics, calorimetry, numerical & audit schematics (4)
  "bomb-calorimetry-and-gas-kinetics-triage": "wave10-core-science",
  "pendulum-gyro-and-forced-oscillator-triage": "wave10-core-science",
  "numerical-ode-stability-and-conditioning-triage": "wave10-core-science",
  "experimental-design-and-governance-audit-triage": "wave10-core-science",
  // Wave 15C-2 optics/microscopy, microfluidics & AFM mechanobiology schematics (3)
  "fluorescence-microscope-alignment-and-snr-triage":
    "wave15-optics-microfluidics",
  "microfluidic-droplet-chip-and-bubble-triage": "wave15-optics-microfluidics",
  "afm-indentation-and-cell-traction-triage": "wave15-optics-microfluidics",
  // Wave 16C-2 lithium-cell EIS & cleanroom HEPA cascade triage schematics (2)
  "battery-eis-and-capacity-fade-triage": "wave16-hardware-energy",
  "cleanroom-hepa-pressure-cascade-triage": "wave16-hardware-energy",
  // Wave 17C-2 semiconductor MOSFET/photodiode & water RO/UV triage schematics (2)
  "semiconductor-mosfet-iv-and-photodiode-triage": "wave17-microsystems-water",
  "water-ro-membrane-fouling-and-uv-triage": "wave17-microsystems-water",
  // Wave 18C-2 synchronous buck converter & biomedical imaging phantom QA schematics (2)
  "power-converter-buck-thermal-and-gate-drive-triage": "wave18-power-imaging",
  "biomedical-imaging-phantom-ct-mri-snr-triage": "wave18-power-imaging",
  // Wave 19C-2 catalytic packed-bed, mass-spec ESI-TOF & robotics Kalman/compliance schematics (3)
  "catalytic-packed-bed-rtd-and-selectivity-triage":
    "wave19-analytical-control",
  "mass-spec-esi-tuning-and-mass-calibration-triage":
    "wave19-analytical-control",
  "robotics-kalman-imu-and-compliance-triage": "wave19-analytical-control",
  // Wave 20C-2 vitrification, UHV/RGA/cryostat & RF VNA/EMI frontier hardware schematics (3)
  "cryopreservation-vitrification-and-warming-triage":
    "wave20-frontier-hardware",
  "uhv-pumpdown-rga-leak-and-cryostat-triage": "wave20-frontier-hardware",
  "rf-vna-s11-matching-and-emi-triage": "wave20-frontier-hardware",
  // Wave 21C flow cytometry FACS, hydrogel DLP bioprinter & RTOS CAN watchdog schematics (3)
  "flow-cytometry-facs-compensation-and-gating-triage": "wave21-frontier-labs",
  "hydrogel-dlp-bioprinter-cure-depth-and-shear-triage": "wave21-frontier-labs",
  "rtos-can-bus-watchdog-and-jitter-triage": "wave21-frontier-labs",
  // Wave 22C protein purification, CRISPR RNP editing & CAR-T manufacturing schematics (3)
  "recombinant-protein-purification-and-sds-page-purity-triage":
    "wave22-protein-editing",
  "crispr-rnp-electroporation-editing-efficiency-triage":
    "wave22-protein-editing",
  "car-t-cell-therapy-manufacturing-release-triage": "wave22-cell-therapy",
};

export const SCHEMATIC_PROTOCOLS = new Set(
  Object.keys(SCHEMATIC_GROUP_BY_PROTOCOL),
);
