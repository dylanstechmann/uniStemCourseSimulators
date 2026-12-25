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
    courseIds: ["lab-measurement", "analytical-chemistry"],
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
    title: "RP-HPLC van Deemter & column fault triage",
    category: "facilities-nuclear",
    courseIds: [
      "analytical-chemistry",
      "biotherapeutic-manufacturing",
      "organic-chemistry-2",
      "biochemistry",
      "drug-discovery-translation",
    ],
  },
  {
    id: "ddpcr-vector-titer-and-contamination-triage",
    title: "ddPCR vector titer, Poisson λ & contamination triage",
    category: "cell-culture",
    courseIds: [
      "gene-therapy",
      "molecular-biology",
      "genetics",
      "biotherapeutic-manufacturing",
      "drug-discovery-translation",
      "synthetic-biology-genetic-circuits",
    ],
  },
  {
    id: "tensile-and-rosette-strain-gauge-triage",
    title: "Tensile bench & 0°/45°/90° strain-rosette triage",
    category: "facilities-nuclear",
    courseIds: [
      "mechanics-of-materials",
      "mechanical-design",
      "statics",
      "statics-materials",
      "materials-science",
      "structural-design-site-systems",
      "precision-manufacturing-open-hardware-fabrication",
    ],
  },
  {
    id: "thermal-hydraulics-loop-and-dnb-margin-triage",
    title: "Electrically heated thermal-hydraulics loop & DNBR margin triage",
    category: "facilities-nuclear",
    courseIds: [
      "nuclear-thermal-hydraulics-materials",
      "nuclear-engineering",
      "heat-mass-transfer",
      "fluid-mechanics",
      "thermodynamics",
      "chemical-engineering-foundations",
      "power-systems-lab-energy",
    ],
  },
  {
    id: "embedded-pid-and-adc-aliasing-triage",
    title: "Embedded PID bring-up & ADC anti-aliasing triage",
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
    ],
  },
  {
    id: "dls-nanoparticle-sizing-and-dlvo-triage",
    title: "DLS nanoparticle sizing & DLVO colloidal stability triage",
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
    title: "Sandwich ELISA 4PL standard-curve & hook-effect triage",
    category: "cell-culture",
    courseIds: [
      "immunology",
      "pharmacology",
      "drug-discovery-translation",
      "tissue-engineered-drug-discovery",
      "analytical-chemistry",
      "biochemistry",
    ],
  },
  {
    id: "concrete-cylinder-compression-and-rebar-qa-triage",
    title: "Concrete cylinder compression & rebar cover/UPV QA triage",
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
    title: "Two-inverter microgrid synchrocheck, 87B relay & droop triage",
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
    title: "UV-Vis 340 nm enzyme kinetics & Beer–Lambert linearity triage",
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
];

export function benchCategoryForProtocol(id: string): BenchCategory | null {
  return benchCatalog.find((item) => item.id === id)?.category ?? null;
}

export function benchProtocolsForCourse(courseId: string): BenchProtocolMeta[] {
  return benchCatalog.filter((item) => item.courseIds.includes(courseId));
}
