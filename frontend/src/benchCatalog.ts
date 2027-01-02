export type BenchCategory =
  | "wet-lab-biosafety"
  | "cell-culture"
  | "automation-electronics-biofab"
  | "facilities-nuclear"
  | "core-science";

export const benchCategories: { id: BenchCategory; label: string }[] = [
  { id: "wet-lab-biosafety", label: "Wet-Lab & Biosafety" },
  { id: "cell-culture", label: "Cell Culture & Stem Cells" },
  {
    id: "automation-electronics-biofab",
    label: "Automation, Electronics & Biofab",
  },
  { id: "facilities-nuclear", label: "Bioprocess, Facilities & Nuclear" },
  { id: "core-science", label: "Core Science, Math & Audit" },
];

export type BenchProtocolMeta = {
  id: string;
  title: string;
  category: BenchCategory;
  courseIds: string[];
};

export const benchCatalog: BenchProtocolMeta[] = [
  {
    id: "micropipette-gravimetric-verification",
    title: "Gravimetric verification of a 1000 µL micropipette",
    category: "wet-lab-biosafety",
    courseIds: [
      "lab-measurement",
      "analytical-chemistry",
      "lab-quality-systems",
    ],
  },
  {
    id: "decimal-dilution-aerobic-plate-count",
    title: "Decimal dilutions and the aerobic plate count",
    category: "wet-lab-biosafety",
    courseIds: ["lab-measurement", "microbiology"],
  },
  {
    id: "class-ii-bsc-session-with-spill",
    title: "Working in a Class II biological safety cabinet, with a spill",
    category: "wet-lab-biosafety",
    courseIds: ["lab-biosafety", "cell-culture-practice"],
  },
  {
    id: "autoclave-waste-load-validation",
    title: "Validating an autoclave cycle for a biohazardous waste load",
    category: "wet-lab-biosafety",
    courseIds: ["lab-biosafety", "microbiology"],
  },
  {
    id: "exposure-incident-first-response",
    title: "The first minutes after an exposure to human cell material",
    category: "wet-lab-biosafety",
    courseIds: ["lab-biosafety", "cell-culture-practice"],
  },
  {
    id: "aseptic-medium-change-with-hidden-contamination",
    title: "Aseptic medium change with hidden contamination",
    category: "cell-culture",
    courseIds: ["cell-culture-practice", "cell-culture-stem-cell-lab"],
  },
  {
    id: "hemocytometer-cell-count-viability",
    title: "Hemocytometer cell count and trypan-blue viability",
    category: "cell-culture",
    courseIds: [
      "cell-culture-practice",
      "cell-culture-stem-cell-lab",
      "cell-biology",
    ],
  },
  {
    id: "filter-sterilize-and-qc-a-supplemented-medium",
    title: "Filter-sterilize and QC a supplemented medium",
    category: "cell-culture",
    courseIds: [
      "cell-culture-practice",
      "cell-culture-stem-cell-lab",
      "biotherapeutic-manufacturing",
    ],
  },
  {
    id: "passage-an-adherent-line-to-a-target-density",
    title: "Passage an adherent line to a target density",
    category: "cell-culture",
    courseIds: [
      "cell-culture-practice",
      "cell-culture-stem-cell-lab",
      "stem-cell-biology",
    ],
  },
  {
    id: "freeze-and-thaw-with-viability-outcomes",
    title: "Freeze and thaw with viability outcomes",
    category: "cell-culture",
    courseIds: [
      "cell-culture-practice",
      "cell-culture-stem-cell-lab",
      "stem-cell-biology",
      "cryobiology-biopreservation-low-temperature-biophysics",
    ],
  },
  {
    id: "diagnose-a-contaminated-culture-from-clues",
    title: "Diagnose a contaminated culture from clues",
    category: "cell-culture",
    courseIds: [
      "cell-culture-practice",
      "cell-culture-stem-cell-lab",
      "microbiology",
    ],
  },
  {
    id: "maintain-an-hpsc-culture-without-spontaneous-differentiation",
    title: "Maintain an hPSC culture without spontaneous differentiation",
    category: "cell-culture",
    courseIds: [
      "cell-culture-practice",
      "cell-culture-stem-cell-lab",
      "stem-cell-biology",
      "regenerative-medicine",
    ],
  },
  {
    id: "autonomous-liquid-handler-calibration",
    title:
      "Autonomous syringe liquid-handler gravimetric calibration & fault triage",
    category: "automation-electronics-biofab",
    courseIds: [
      "autonomous-labs-automation",
      "robotics-mechatronics",
      "instrumentation-and-sensors",
      "lab-measurement",
      "precision-manufacturing-open-hardware-fabrication",
      "computer-vision-perception-autonomous-robotics",
    ],
  },
  {
    id: "electronic-bench-power-and-opamp-triage",
    title: "Bench power bring-up & op-amp amplifier fault triage",
    category: "automation-electronics-biofab",
    courseIds: [
      "analog-electronics",
      "circuits-1",
      "circuits-2",
      "instrumentation-and-sensors",
      "embedded-systems",

      "pcb-design-fabrication",
    ],
  },
  {
    id: "scaffold-bioprinting-rheology-and-crosslink-check",
    title: "Extrusion bioprinting printability & UV crosslink verification",
    category: "automation-electronics-biofab",
    courseIds: [
      "biomaterials",
      "materials-engineering-fabrication",
      "regenerative-medicine",
      "biomedical-engineering-design",
    ],
  },
  {
    id: "bioreactor-dissolved-oxygen-cascade",
    title: "Stirred-tank bioreactor dissolved-oxygen cascade & aeration triage",
    category: "facilities-nuclear",
    courseIds: [
      "bioreactors",
      "biotherapeutic-manufacturing",
      "chemical-engineering-foundations",
      "chemical-process-design-scale-up",
      "synthetic-biology-genetic-circuits",
      "chemical-reaction-engineering-catalysis-separations",
    ],
  },
  {
    id: "synthetic-radiation-shielding-interlock-audit",
    title: "Synthetic radiation-shielding & interlock boundary audit",
    category: "facilities-nuclear",
    courseIds: [
      "nuclear-engineering",
      "nuclear-thermal-hydraulics-materials",
      "radiation-detection-measurement",
      "nuclear-systems-integration-capstone",
      "plasma-physics-fusion-vacuum-cryogenic-systems",
      "lab-biosafety",
    ],
  },
  {
    id: "gamma-spectroscopy-mca-deadtime-triage",
    title: "Gamma-ray MCA calibration, dead-time & Currie MDA triage",
    category: "facilities-nuclear",
    courseIds: [
      "radiation-detection-measurement",
      "nuclear-systems-integration-capstone",
      "nuclear-engineering",
      "nuclear-thermal-hydraulics-materials",
      "instrumentation-and-sensors",
    ],
  },
  {
    id: "hplc-van-deemter-and-column-triage",
    title: "RP-HPLC Van Deemter efficiency & column/detector triage",
    category: "facilities-nuclear",
    courseIds: [
      "analytical-chemistry",
      "biotherapeutic-manufacturing",
      "organic-chemistry-2",
      "biochemistry",
      "drug-discovery-translation",
      "protein-engineering-structural-bioinformatics",
      "chemical-reaction-engineering-catalysis-separations",
    ],
  },
  {
    id: "ddpcr-vector-titer-and-contamination-triage",
    title: "Synthetic ddPCR AAV vector titer & contamination triage",
    category: "cell-culture",
    courseIds: [
      "gene-therapy",
      "molecular-biology",
      "genetics",
      "biotherapeutic-manufacturing",
      "drug-discovery-translation",
      "synthetic-biology-genetic-circuits",
      "epigenetics-multiomics-aging-biomarkers",
    ],
  },
  {
    id: "tensile-and-rosette-strain-gauge-triage",
    title: "Uniaxial tensile & 0°/45°/90° rosette strain-gauge triage",
    category: "facilities-nuclear",
    courseIds: [
      "mechanics-of-materials",
      "mechanical-design",
      "statics",
      "statics-materials",
      "materials-science",
      "structural-design-site-systems",
      "precision-manufacturing-open-hardware-fabrication",

      "metallurgy-materials-processing",
    ],
  },
  {
    id: "thermal-hydraulics-loop-and-dnb-margin-triage",
    title: "Pressurized thermal-hydraulics loop & DNB margin triage",
    category: "facilities-nuclear",
    courseIds: [
      "nuclear-thermal-hydraulics-materials",
      "nuclear-engineering",
      "plasma-physics-fusion-vacuum-cryogenic-systems",
      "heat-mass-transfer",
      "fluid-mechanics",
      "thermodynamics",
      "chemical-engineering-foundations",
      "power-systems-lab-energy",
    ],
  },
  {
    id: "embedded-pid-and-adc-aliasing-triage",
    title: "Embedded PID loop bring-up & ADC aliasing triage",
    category: "automation-electronics-biofab",
    courseIds: [
      "embedded-systems",
      "feedback-control",
      "signals-and-systems",
      "digital-electronics",
      "computer-architecture-embedded-systems",
      "robotics-mechatronics",
      "robotics",
      "signals-control",
      "computer-vision-perception-autonomous-robotics",
    ],
  },
  {
    id: "dls-nanoparticle-sizing-and-dlvo-triage",
    title:
      "Dynamic light scattering (DLS) nanoparticle sizing & DLVO stability triage",
    category: "automation-electronics-biofab",
    courseIds: [
      "nanomedicine",
      "biophysics",
      "biomaterials",
      "physical-chemistry",
      "materials-science",
    ],
  },
  {
    id: "elisa-standard-curve-and-hook-effect-triage",
    title: "Synthetic sandwich ELISA 4PL standard curve & hook-effect triage",
    category: "cell-culture",
    courseIds: [
      "immunology",
      "pharmacology",
      "drug-discovery-translation",
      "tissue-engineered-drug-discovery",
      "analytical-chemistry",
      "biochemistry",
      "protein-engineering-structural-bioinformatics",
      "systems-pharmacology-pkpd-drug-metabolism",
    ],
  },
  {
    id: "concrete-cylinder-compression-and-rebar-qa-triage",
    title: "Concrete cylinder compression & structural rebar QA triage",
    category: "facilities-nuclear",
    courseIds: [
      "construction-engineering",
      "structural-design-site-systems",
      "agriculture-construction-habitats",
      "mechanics-of-materials",
      "materials-engineering-fabrication",
    ],
  },
  {
    id: "microgrid-inverter-sync-and-relay-triage",
    title: "Microgrid inverter synchronization & protective relay triage",
    category: "facilities-nuclear",
    courseIds: [
      "power-systems-lab-energy",
      "circuits",
      "circuits-1",
      "circuits-2",
      "analog-electronics",
      "feedback-control",
    ],
  },
  {
    id: "enzyme-kinetics-and-uv-vis-unknown-triage",
    title: "Enzyme kinetics & UV-Vis 340 nm unknown triage",
    category: "wet-lab-biosafety",
    courseIds: [
      "biochemistry",
      "physical-chemistry",
      "organic-chemistry",
      "organic-chemistry-2",
      "general-chemistry-2",
      "medicinal-chemistry",
      "cell-biology",
      "physiology",
      "protein-engineering-structural-bioinformatics",
      "systems-pharmacology-pkpd-drug-metabolism",
    ],
  },
  {
    id: "afm-indentation-and-cell-traction-triage",
    title: "AFM nanoindentation & cell-traction mechanobiology triage",
    category: "core-science",
    courseIds: [
      "cellular-biomechanics",
      "developmental-biology",
      "geroscience",
      "transport",
      "biophysics",
      "biomaterials",
    ],
  },
  {
    id: "bomb-calorimetry-and-gas-kinetics-triage",
    title: "Isoperibol calorimetry, ideal-gas & transport closure triage",
    category: "core-science",
    courseIds: [
      "general-chemistry-1",
      "transport",
      "statistical-quantum-physics",
      "engineering-design-experimental-methods",
      "thermodynamics",
      "physical-chemistry",
      "chemical-engineering-foundations",
    ],
  },
  {
    id: "pendulum-gyro-and-forced-oscillator-triage",
    title:
      "Forced damped oscillator, resonance & sensor-DAQ calibration triage",
    category: "core-science",
    courseIds: [
      "physics-mechanics",
      "dynamics",
      "physics-em",
      "calculus-1",
      "calculus-2",
      "differential-equations",
      "precalculus",
      "engineering-design-experimental-methods",
    ],
  },
  {
    id: "numerical-ode-stability-and-conditioning-triage",
    title:
      "Numerical solver conditioning, stiff-ODE step control & vector-field verification triage",
    category: "core-science",
    courseIds: [
      "linear-algebra",
      "calculus-3",
      "numerical-methods",
      "programming",
      "differential-equations",
      "precalculus",
      "physics-em",
      "computational-biology-bioinformatics",
      "machine-learning-autonomous-science",
    ],
  },
  {
    id: "experimental-design-and-governance-audit-triage",
    title:
      "Pre-registered experimental power, confounding & data-governance audit triage",
    category: "core-science",
    courseIds: [
      "statistics",
      "bioethics",
      "geroscience",
      "developmental-biology",
      "engineering-design-experimental-methods",
      "drug-discovery-translation",
      "genetics",
      "computational-biology-bioinformatics",
      "machine-learning-autonomous-science",
      "epigenetics-multiomics-aging-biomarkers",
      "systems-reliability-safety-engineering",
    ],
  },
  {
    id: "fluorescence-microscope-alignment-and-snr-triage",
    title: "Fluorescence microscope Köhler alignment, bleaching & SNR triage",
    category: "core-science",
    courseIds: [
      "optics-photonics-microscopy",
      "cell-biology",
      "biophysics",
      "biomedical-engineering-design",
      "computer-vision-perception-autonomous-robotics",
    ],
  },
  {
    id: "microfluidic-droplet-chip-and-bubble-triage",
    title:
      "Microfluidic flow-focusing chip priming, bubble purge & droplet CV triage",
    category: "automation-electronics-biofab",
    courseIds: [
      "microfluidics-lab-on-a-chip",
      "fluid-mechanics",
      "autonomous-labs-automation",
      "tissue-engineered-drug-discovery",
    ],
  },
  {
    id: "battery-eis-and-capacity-fade-triage",
    title: "Lithium-cell cycling, EIS impedance & thermal-interlock triage",
    category: "facilities-nuclear",
    courseIds: [
      "electrochemistry-batteries-energy-storage",
      "power-systems-lab-energy",
      "physical-chemistry",
      "instrumentation-and-sensors",
    ],
  },
  {
    id: "cleanroom-hepa-pressure-cascade-triage",
    title:
      "Cleanroom positive-pressure cascade, HEPA integrity & particle-count triage",
    category: "facilities-nuclear",
    courseIds: [
      "hvac-cleanrooms-environmental-control",
      "lab-biosafety",
      "construction-engineering",
      "biotherapeutic-manufacturing",
    ],
  },
  {
    id: "semiconductor-mosfet-iv-and-photodiode-triage",
    title:
      "Semiconductor MOSFET I–V, gate-leakage & photodiode responsivity triage",
    category: "automation-electronics-biofab",
    courseIds: [
      "semiconductor-devices-photonics-microfabrication",
      "analog-electronics",
      "digital-electronics",
      "optics-photonics-microscopy",
      "materials-science",
    ],
  },
  {
    id: "water-ro-membrane-fouling-and-uv-triage",
    title:
      "Reverse-osmosis membrane fouling, salt-rejection & UV-C fluence triage",
    category: "facilities-nuclear",
    courseIds: [
      "water-resources-closed-loop-environmental-engineering",
      "fluid-mechanics",
      "chemical-engineering-foundations",
      "hvac-cleanrooms-environmental-control",
      "agriculture-construction-habitats",
    ],
  },
  {
    id: "power-converter-buck-thermal-and-gate-drive-triage",
    title:
      "Synchronous buck converter gate-drive, inductor-saturation & thermal triage",
    category: "automation-electronics-biofab",
    courseIds: [
      "power-electronics-motor-drives-actuation",
      "power-systems-lab-energy",
      "analog-electronics",
      "robotics-mechatronics",
      "circuits-2",
    ],
  },
  {
    id: "biomedical-imaging-phantom-ct-mri-snr-triage",
    title:
      "Biomedical imaging phantom CT HU, MRI B₀/RF SNR & ultrasound coupling triage",
    category: "core-science",
    courseIds: [
      "biomedical-imaging-medical-physics-diagnostics",
      "optics-photonics-microscopy",
      "radiation-detection-measurement",
      "biophysics",
      "biomedical-engineering-design",
    ],
  },
  {
    id: "catalytic-packed-bed-rtd-and-selectivity-triage",
    title: "Catalytic packed-bed RTD, pore-diffusion & selectivity triage",
    category: "facilities-nuclear",
    courseIds: [
      "chemical-reaction-engineering-catalysis-separations",
      "chemical-process-design-scale-up",
      "chemical-engineering-foundations",
      "heat-mass-transfer",
      "physical-chemistry",
    ],
  },
  {
    id: "mass-spec-esi-tuning-and-mass-calibration-triage",
    title: "ESI-TOF mass-spec tuning, mass calibration & vacuum triage",
    category: "core-science",
    courseIds: [
      "mass-spectrometry-proteomics-bioanalytical-instrumentation",
      "analytical-chemistry",
      "biochemistry",
      "epigenetics-multiomics-aging-biomarkers",
      "cryobiology-biopreservation-low-temperature-biophysics",
      "plasma-physics-fusion-vacuum-cryogenic-systems",

      "molecular-oncology",
    ],
  },
  {
    id: "robotics-kalman-imu-and-compliance-triage",
    title:
      "Desktop 2-DOF robot Kalman IMU, encoder latency & compliance triage",
    category: "automation-electronics-biofab",
    courseIds: [
      "optimal-control-state-estimation-robot-manipulation",
      "computer-vision-perception-autonomous-robotics",
      "robotics-mechatronics",
      "feedback-control",
      "autonomous-labs-automation",
    ],
  },
  {
    id: "cryopreservation-vitrification-and-warming-triage",
    title:
      "Cryopreservation vitrification, critical warming & osmotic-shock triage",
    category: "cell-culture",
    courseIds: [
      "cryobiology-biopreservation-low-temperature-biophysics",
      "quantitative-neuroscience-neural-engineering",
      "cell-culture-practice",
      "cell-culture-stem-cell-lab",
      "regenerative-medicine",
      "biophysics",
    ],
  },
  {
    id: "uhv-pumpdown-rga-leak-and-cryostat-triage",
    title: "UHV pumpdown, RGA leak diagnostics & cryostat MLI boil-off triage",
    category: "facilities-nuclear",
    courseIds: [
      "plasma-physics-fusion-vacuum-cryogenic-systems",
      "computational-mechanics-fem-cfd-multiphysics",
      "semiconductor-devices-photonics-microfabrication",
      "mass-spectrometry-proteomics-bioanalytical-instrumentation",
      "nuclear-engineering",
      "thermodynamics",
    ],
  },
  {
    id: "rf-vna-s11-matching-and-emi-triage",
    title: "RF VNA SOLT calibration, S₁₁ stub matching & enclosure EMI triage",
    category: "automation-electronics-biofab",
    courseIds: [
      "rf-microwave-electromagnetics-antennas",
      "algorithms-data-structures-scientific-software",
      "biomedical-imaging-medical-physics-diagnostics",
      "analog-electronics",
      "physics-em",
      "circuits-2",
    ],
  },
  {
    id: "flow-cytometry-facs-compensation-and-gating-triage",
    title:
      "Flow cytometry & FACS compensation, doublet gating & fluidics triage",
    category: "wet-lab-biosafety",
    courseIds: [
      "flow-cytometry-single-cell-spatial-omics",
      "cell-biology",
      "immunology",
      "optics-photonics-microscopy",
    ],
  },
  {
    id: "hydrogel-dlp-bioprinter-cure-depth-and-shear-triage",
    title:
      "Hydrogel DLP bioprinter cure-depth, working curve & nozzle shear triage",
    category: "automation-electronics-biofab",
    courseIds: [
      "polymer-science-hydrogels-biofabrication-3d-printing",
      "biomaterials",
      "materials-engineering-fabrication",
      "bioreactors",
    ],
  },
  {
    id: "rtos-can-bus-watchdog-and-jitter-triage",
    title: "RTOS scheduling jitter, CAN bus termination & watchdog triage",
    category: "automation-electronics-biofab",
    courseIds: [
      "operating-systems-realtime-distributed-lab-computing",
      "embedded-systems",
      "computer-architecture-embedded-systems",
      "autonomous-labs-automation",
    ],
  },
  {
    id: "recombinant-protein-purification-and-sds-page-purity-triage",
    title:
      "Recombinant protein purification, SEC polishing & SDS-PAGE purity triage",
    category: "core-science",
    courseIds: [
      "protein-engineering-structural-bioinformatics",
      "biochemistry",
      "mass-spectrometry-proteomics-bioanalytical-instrumentation",

      "molecular-lab-practice",
    ],
  },
  {
    id: "crispr-rnp-electroporation-editing-efficiency-triage",
    title: "CRISPR RNP electroporation, editing efficiency & viability triage",
    category: "cell-culture",
    courseIds: [
      "gene-therapy",
      "molecular-biology",
      "synthetic-biology-genetic-circuits",
      "genetics",

      "molecular-lab-practice",
    ],
  },
  {
    id: "car-t-cell-therapy-manufacturing-release-triage",
    title:
      "CAR-T cell-therapy manufacturing, expansion & release-awareness triage",
    category: "facilities-nuclear",
    courseIds: [
      "biotherapeutic-manufacturing",
      "immunology",
      "regenerative-medicine",
      "bioreactors",

      "molecular-oncology",
    ],
  },
];

export function benchCategoryForProtocol(id: string): BenchCategory | null {
  return benchCatalog.find((item) => item.id === id)?.category ?? null;
}

export function benchProtocolsForCourse(courseId: string): BenchProtocolMeta[] {
  return benchCatalog.filter((item) => item.courseIds.includes(courseId));
}
