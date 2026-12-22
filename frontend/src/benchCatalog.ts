export type BenchCategory =
  | "wet-lab-biosafety"
  | "cell-culture"
  | "automation-electronics-biofab"
  | "facilities-nuclear";

export const benchCategories: { id: BenchCategory; label: string }[] = [
  { id: "wet-lab-biosafety", label: "Wet-Lab & Biosafety" },
  { id: "cell-culture", label: "Cell Culture & Stem Cells" },
  {
    id: "automation-electronics-biofab",
    label: "Automation, Electronics & Biofab",
  },
  { id: "facilities-nuclear", label: "Bioprocess, Facilities & Nuclear" },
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
    ],
  },
  {
    id: "synthetic-radiation-shielding-interlock-audit",
    title: "Synthetic radiation-shielding & interlock boundary audit",
    category: "facilities-nuclear",
    courseIds: [
      "nuclear-engineering",
      "nuclear-thermal-hydraulics-materials",
      "lab-biosafety",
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
];

export function benchCategoryForProtocol(id: string): BenchCategory | null {
  return benchCatalog.find((item) => item.id === id)?.category ?? null;
}

export function benchProtocolsForCourse(courseId: string): BenchProtocolMeta[] {
  return benchCatalog.filter((item) => item.courseIds.includes(courseId));
}
