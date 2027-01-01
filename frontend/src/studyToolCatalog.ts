export type StudyToolId =
  | "dilution"
  | "buffer"
  | "enzyme"
  | "rc"
  | "diffusion"
  | "ohm"
  | "crystal-diffraction"
  | "stream-balance"
  | "tolerance-stack"
  | "process-capability"
  | "habitat-ledger"
  | "habitat-outage"
  | "workspace-overlap"
  | "water-storage-interval"
  | "storage-vs-generation-dispatch"
  | "wlc-polymer-force"
  | "nernst-ghk-membrane"
  | "dlvo-colloid-stability"
  | "scaffold-porosity-modulus"
  | "reactor-six-factor"
  | "gamma-shielding-attenuation"
  | "carnot-rankine-cycle"
  | "pipe-reynolds-darcy"
  | "beam-bending-deflection"
  | "second-order-control-response"
  | "adc-quantization-nyquist"
  | "dose-response-hill-binding"
  | "cell-population-doublings-passage"
  | "hardy-weinberg-chi-square"
  | "beer-lambert-lod-calibration"
  | "arrhenius-eyring-kinetics"
  | "rlc-impedance-resonance"
  | "opamp-gain-gbw-margin"
  | "digital-logic-timing-power"
  | "projectile-harmonic-dynamics"
  | "matrix-2x2-eigen-condition"
  | "numerical-ode-stability-error"
  | "sample-size-confidence-interval"
  | "exponential-logistic-growth"
  | "bolt-preload-shaft-torsion"
  | "bioethics-dp-fdr-budget"
  | "biosafety-ach-bigelow-clearance"
  | "bateman-decay-counting"
  | "one-group-inhour-prompt-jump"
  | "counting-statistics-mda"
  | "dnbr-quality-margin"
  | "natural-circulation-margin"
  | "decay-heat-shutdown-budget"
  | "activation-saturation-activity"
  | "fuel-pin-radial-conduction"
  | "multilayer-shield-transmission"
  | "qpcr-amplification-efficiency"
  | "viral-vector-moi-poisson"
  | "nanocarrier-two-compartment-pk"
  | "planar-2link-kinematics-jacobian"
  | "cache-amat-amdahl-roofline"
  | "lumped-biot-heat-exchanger"
  | "euler-buckling-column-capacity"
  | "boltzmann-partition-quantum-well"
  | "optics-abbe-gaussian-snr"
  | "microfluidic-poiseuille-peclet"
  | "bioinformatics-fba-hill-fdr"
  | "bayes-opt-gp-acquisition"
  | "electrochem-nernst-butler-volmer"
  | "manufacturing-taylor-mrr-abbe"
  | "synbio-rbs-toggle-burden"
  | "hvac-cleanroom-ach-psychrometrics"
  | "semiconductor-pn-mosfet-lithography"
  | "protein-folding-spr-library"
  | "vision-stereo-depth-ransac"
  | "water-ro-osmotic-uv-disinfection"
  | "imaging-ct-mri-ultrasound-snr"
  | "power-buck-mosfet-bldc-drive"
  | "catalysis-thiele-effectiveness-breakthrough"
  | "epigenetics-methylation-gompertz-clock"
  | "cryo-vitrification-warming-osmotic"
  | "mass-spec-quadrupole-tof-resolution"
  | "control-lqr-kalman-mpc-horizon"
  | "plasma-lawson-vacuum-conductance"
  | "neuro-hodgkin-huxley-cable-length"
  | "algo-complexity-amdahl-roofline-queue"
  | "rf-smith-vswr-friis-link-budget"
  | "fea-cfd-mesh-gci-cfl-peclet"
  | "pkpd-two-compartment-emax"
  | "flow-cytometry-compensation-poisson"
  | "rtos-rms-edf-schedulability-jitter"
  | "hydrogel-flory-rehner-bioink-shear"
  | "uncertainty-propagation-sigfigs"
  | "bioreactor-kla-otr"
  | "servo-actuator-torque-inertia"
  | "pv-array-battery-autonomy";

export type StudyToolCategory =
  "foundational" | "regenerative" | "autonomous-labs" | "facilities-nuclear";

export type StudyToolChunkKey =
  | "foundational-math-physics"
  | "foundational-chem-analytical"
  | "regenerative-bio"
  | "regenerative-delivery-tissue"
  | "autonomous-robotics"
  | "autonomous-computing"
  | "facilities-core"
  | "facilities-nuclear-reactor"
  | "facilities-radiation-energy";

export const studyToolCategories: { id: StudyToolCategory; label: string }[] = [
  {
    id: "foundational",
    label: "Foundational STEM & Core",
  },
  {
    id: "regenerative",
    label: "Regenerative & Bioengineering",
  },
  {
    id: "autonomous-labs",
    label: "Autonomous Labs & Robotics",
  },
  {
    id: "facilities-nuclear",
    label: "Facilities, Energy & Nuclear",
  },
];

export type StudyToolMeta = {
  id: StudyToolId;
  category: StudyToolCategory;
  chunk: StudyToolChunkKey;
  title: string;
  description: string;
  courseIds: string[];
};

export const studyToolCatalog: StudyToolMeta[] = [
  {
    id: "dilution",
    category: "foundational",
    chunk: "foundational-chem-analytical",
    title: "Dilution",
    description:
      "Find the stock and diluent volumes for a target concentration.",
    courseIds: ["cell-biology", "general-chemistry-1", "bioreactors"],
  },
  {
    id: "buffer",
    category: "foundational",
    chunk: "foundational-chem-analytical",
    title: "Buffer pH",
    description:
      "Explore the Henderson–Hasselbalch concentration approximation.",
    courseIds: ["general-chemistry-2", "cell-biology"],
  },
  {
    id: "enzyme",
    category: "foundational",
    chunk: "foundational-chem-analytical",
    title: "Enzyme kinetics",
    description: "Calculate a rate in the simple Michaelis–Menten model.",
    courseIds: ["cell-biology", "biochemistry"],
  },
  {
    id: "rc",
    category: "foundational",
    chunk: "foundational-math-physics",
    title: "RC charging and discharging",
    description:
      "Compare voltage during charging with voltage and stored energy during discharge through the same resistor.",
    courseIds: ["circuits", "physics-em"],
  },
  {
    id: "diffusion",
    category: "foundational",
    chunk: "foundational-chem-analytical",
    title: "Diffusion timescale",
    description:
      "Compare a characteristic diffusion time with the ensemble time for a cloud to spread in free space along a line or across a plane.",
    courseIds: ["transport", "cell-biology"],
  },
  {
    id: "ohm",
    category: "foundational",
    chunk: "foundational-math-physics",
    title: "Ohm’s law",
    description: "Calculate current and dissipated power for a resistive load.",
    courseIds: ["circuits", "physics-em", "pcb-design-fabrication"],
  },
  {
    id: "crystal-diffraction",
    category: "foundational",
    chunk: "foundational-chem-analytical",
    title: "Cubic crystal diffraction",
    description:
      "Calculate cubic interplanar spacing and a first-order Bragg angle for a synthetic reflection.",
    courseIds: ["materials-science"],
  },
  {
    id: "stream-balance",
    category: "foundational",
    chunk: "foundational-chem-analytical",
    title: "Reactive stream balance",
    description:
      "Close a steady synthetic reactor/separator balance for generic species A and B.",
    courseIds: ["chemical-engineering-foundations"],
  },
  {
    id: "tolerance-stack",
    category: "foundational",
    chunk: "foundational-chem-analytical",
    title: "Tolerance stack",
    description:
      "Compare a three-term arithmetic worst-case stack with a conditional independent RSS model.",
    courseIds: ["materials-engineering-fabrication"],
  },
  {
    id: "process-capability",
    category: "foundational",
    chunk: "foundational-chem-analytical",
    title: "Process capability indices",
    description:
      "Calculate Cp and Cpk only for an explicitly declared stable synthetic process.",
    courseIds: [
      "materials-engineering-fabrication",
      "chemical-process-design-scale-up",
      "lab-quality-systems",
      "systems-reliability-safety-engineering",
    ],
  },
  {
    id: "habitat-ledger",
    category: "facilities-nuclear",
    chunk: "facilities-core",
    title: "Habitat ledger",
    description:
      "Estimate daily light, equipment-energy and water accounting for a habitat model.",
    courseIds: [
      "agriculture-construction-habitats",
      "biochemistry",
      "circuits",
    ],
  },
  {
    id: "habitat-outage",
    category: "facilities-nuclear",
    chunk: "facilities-core",
    title: "Habitat outage budget",
    description:
      "Check whether a backup source can supply a constant electrical load throughout a synthetic outage.",
    courseIds: ["agriculture-construction-habitats", "circuits"],
  },
  {
    id: "workspace-overlap",
    category: "autonomous-labs",
    chunk: "autonomous-robotics",
    title: "Shared workspace timing",
    description:
      "Check whether two tasks reserve the same exclusive zone at overlapping times.",
    courseIds: ["robotics", "agriculture-construction-habitats"],
  },
  {
    id: "water-storage-interval",
    category: "facilities-nuclear",
    chunk: "facilities-core",
    title: "Water storage interval",
    description:
      "Account for an agricultural water withdrawal, a shortfall, and any water left for the next interval.",
    courseIds: [
      "agriculture-construction-habitats",
      "chemical-engineering-foundations",
    ],
  },
  {
    id: "storage-vs-generation-dispatch",
    category: "facilities-nuclear",
    chunk: "facilities-core",
    title: "Storage vs generation & booking custody",
    description:
      "Compare cyclic generation and storage capacity across two intervals, then check whether an inert task fits spilled energy, half-open zone timing and custody handoff rules.",
    courseIds: ["agriculture-construction-habitats", "robotics"],
  },
  {
    id: "wlc-polymer-force",
    category: "regenerative",
    chunk: "regenerative-bio",
    title: "Worm-like chain (WLC) force",
    description:
      "Compute Marko–Siggia entropic stretching force, thermal energy scale, and low-force spring stiffness for a semiflexible biopolymer.",
    courseIds: [
      "biophysics",
      "cellular-biomechanics",
      "statistical-quantum-physics",
    ],
  },
  {
    id: "nernst-ghk-membrane",
    category: "regenerative",
    chunk: "regenerative-bio",
    title: "Nernst & GHK membrane potential",
    description:
      "Compare K⁺ and Na⁺ Nernst equilibrium potentials with the two-ion Goldman–Hodgkin–Katz steady-state membrane potential.",
    courseIds: ["biophysics", "physiology", "molecular-biology"],
  },
  {
    id: "dlvo-colloid-stability",
    category: "regenerative",
    chunk: "regenerative-delivery-tissue",
    title: "DLVO colloidal interaction potential",
    description:
      "Compare electrostatic double-layer repulsion and van der Waals attraction between identical synthetic nanoparticles in aqueous 1:1 electrolyte.",
    courseIds: ["nanomedicine", "physical-chemistry", "biomaterials"],
  },
  {
    id: "scaffold-porosity-modulus",
    category: "regenerative",
    chunk: "regenerative-delivery-tissue",
    title: "Scaffold porosity, degradation & Darcy flow",
    description:
      "Estimate open-cell scaffold modulus scaling, first-order hydrolytic stiffness decay with parallel tissue sharing, and creeping-flow Darcy perfusion velocity.",
    courseIds: ["biomaterials", "materials-science", "regenerative-medicine"],
  },
  {
    id: "reactor-six-factor",
    category: "facilities-nuclear",
    chunk: "facilities-nuclear-reactor",
    title: "Six-factor neutron multiplication",
    description:
      "Evaluate infinite and effective multiplication factors, reactivity in pcm and dollars, and prompt-critical margin for a synthetic lumped core.",
    courseIds: ["nuclear-engineering", "statistical-quantum-physics"],
  },
  {
    id: "gamma-shielding-attenuation",
    category: "facilities-nuclear",
    chunk: "facilities-radiation-energy",
    title: "Gamma attenuation & buildup",
    description:
      "Compare narrow-beam exponential attenuation with a buildup-adjusted synthetic transmission rate, half-value layer, and tenth-value layer.",
    courseIds: ["nuclear-engineering", "nuclear-thermal-hydraulics-materials"],
  },
  {
    id: "carnot-rankine-cycle",
    category: "facilities-nuclear",
    chunk: "facilities-radiation-energy",
    title: "Carnot limit & cycle entropy balance",
    description:
      "Compare the reversible Carnot ceiling against an irreversible heat-engine cycle, tracking net power, rejected heat, and entropy generation.",
    courseIds: [
      "thermodynamics",
      "power-systems-lab-energy",
      "heat-mass-transfer",
    ],
  },
  {
    id: "pipe-reynolds-darcy",
    category: "facilities-nuclear",
    chunk: "facilities-core",
    title: "Pipe Reynolds & Darcy–Weisbach drop",
    description:
      "Evaluate pipe Reynolds number, laminar vs declared turbulent Darcy–Weisbach pressure drop, volumetric flow, hydraulic power, and Péclet number.",
    courseIds: ["fluid-mechanics", "heat-mass-transfer", "bioreactors"],
  },
  {
    id: "beam-bending-deflection",
    category: "facilities-nuclear",
    chunk: "facilities-core",
    title: "Beam bending stress & deflection",
    description:
      "Calculate second moment of area, maximum bending stress, deflection, and elastic yield margin for a rectangular beam under a point load.",
    courseIds: [
      "statics",
      "mechanics-of-materials",
      "construction-engineering",
      "structural-design-site-systems",
      "metallurgy-materials-processing",
    ],
  },
  {
    id: "second-order-control-response",
    category: "autonomous-labs",
    chunk: "autonomous-robotics",
    title: "Second-order step & frequency response",
    description:
      "Compute damped oscillation frequency, percent overshoot, peak time, 2% settling estimate, and resonant peak for a canonical second-order system.",
    courseIds: [
      "signals-and-systems",
      "feedback-control",
      "robotics-mechatronics",
      "signals-control",
    ],
  },
  {
    id: "adc-quantization-nyquist",
    category: "autonomous-labs",
    chunk: "autonomous-computing",
    title: "ADC quantization, Nyquist & RC settling",
    description:
      "Calculate ideal LSB step size, RMS quantization noise, sinusoidal SQNR, Nyquist oversampling ratio, and half-LSB sample-and-hold RC settling time.",
    courseIds: [
      "embedded-systems",
      "instrumentation-and-sensors",
      "computer-architecture-embedded-systems",
      "autonomous-labs-automation",
    ],
  },
  {
    id: "dose-response-hill-binding",
    category: "regenerative",
    chunk: "regenerative-delivery-tissue",
    title: "Hill receptor–ligand binding",
    description:
      "Calculate equilibrium fractional occupancy, synthetic assay response, pKd affinity index, and EC90/EC10 dynamic-range span.",
    courseIds: [
      "pharmacology",
      "medicinal-chemistry",
      "drug-discovery-translation",
      "tissue-engineered-drug-discovery",
      "molecular-oncology",
    ],
  },
  {
    id: "cell-population-doublings-passage",
    category: "regenerative",
    chunk: "regenerative-delivery-tissue",
    title: "Cell population doublings & split ratio",
    description:
      "Compute passage population doubling increment (ΔPDL), cumulative PDL, specific growth rate, doubling time, and next-passage split ratio.",
    courseIds: [
      "cell-culture-practice",
      "cell-culture-stem-cell-lab",
      "stem-cell-biology",
      "microbiology",
      "geroscience",
      "developmental-biology",
    ],
  },
  {
    id: "hardy-weinberg-chi-square",
    category: "regenerative",
    chunk: "regenerative-bio",
    title: "Hardy–Weinberg & χ² equilibrium test",
    description:
      "Estimate biallelic allele frequencies, expected genotype counts, observed vs expected heterozygosity, and 1-df Pearson χ² statistic.",
    courseIds: ["genetics", "gene-therapy", "immunology"],
  },
  {
    id: "beer-lambert-lod-calibration",
    category: "foundational",
    chunk: "foundational-chem-analytical",
    title: "Beer–Lambert & calibration LOD/LOQ",
    description:
      "Convert absorbance to percent transmittance and concentration, and compute synthetic linear-calibration LOD and LOQ from blank scatter.",
    courseIds: [
      "analytical-chemistry",
      "lab-measurement",
      "organic-chemistry-2",
      "biotherapeutic-manufacturing",
      "molecular-lab-practice",
    ],
  },
  {
    id: "arrhenius-eyring-kinetics",
    category: "foundational",
    chunk: "foundational-chem-analytical",
    title: "Arrhenius kinetics & Q10 scaling",
    description:
      "Project a first-order rate constant and half-life to a new temperature using activation energy Ea and compute the local Q10 factor.",
    courseIds: [
      "organic-chemistry",
      "organic-chemistry-2",
      "physical-chemistry",
      "medicinal-chemistry",
      "biotherapeutic-manufacturing",
      "metallurgy-materials-processing",
    ],
  },
  {
    id: "rlc-impedance-resonance",
    category: "autonomous-labs",
    chunk: "autonomous-robotics",
    title: "Series RLC impedance & resonance",
    description:
      "Compute resonant frequency, inductive/capacitive reactances, total impedance magnitude and phase, quality factor Q, and −3 dB bandwidth.",
    courseIds: [
      "circuits-1",
      "circuits-2",
      "analog-electronics",
      "physics-em",
      "pcb-design-fabrication",
    ],
  },
  {
    id: "opamp-gain-gbw-margin",
    category: "autonomous-labs",
    chunk: "autonomous-robotics",
    title: "Op-amp gain, GBW & slew-rate limit",
    description:
      "Compare signal gain, noise gain, small-signal −3 dB bandwidth, and full-power slew-rate bandwidth for inverting and non-inverting op-amp stages.",
    courseIds: [
      "analog-electronics",
      "circuits-2",
      "instrumentation-and-sensors",
      "biomedical-engineering-design",
      "pcb-design-fabrication",
    ],
  },
  {
    id: "digital-logic-timing-power",
    category: "autonomous-labs",
    chunk: "autonomous-computing",
    title: "Digital timing slack & CMOS power",
    description:
      "Evaluate synchronous setup and hold timing slacks, maximum clock frequency, and dynamic CMOS switching power.",
    courseIds: [
      "digital-electronics",
      "computer-architecture-embedded-systems",
      "embedded-systems",
    ],
  },
  {
    id: "projectile-harmonic-dynamics",
    category: "foundational",
    chunk: "foundational-math-physics",
    title: "Damped spring–mass oscillator",
    description:
      "Compute natural frequency, period, critical damping, damping ratio, initial stored elastic energy, and damped frequency for a 1-DOF oscillator.",
    courseIds: [
      "physics-mechanics",
      "dynamics",
      "mechanical-design",
      "statics-materials",
    ],
  },
  {
    id: "matrix-2x2-eigen-condition",
    category: "foundational",
    chunk: "foundational-math-physics",
    title: "2×2 matrix eigenvalues & condition number",
    description:
      "Evaluate trace, determinant, Frobenius norm, real or complex-conjugate eigenvalues, singular values, and 2-norm condition number κ₂(A).",
    courseIds: [
      "linear-algebra",
      "differential-equations",
      "numerical-methods",
      "programming",
      "calculus-3",
    ],
  },
  {
    id: "numerical-ode-stability-error",
    category: "foundational",
    chunk: "foundational-math-physics",
    title: "ODE Euler vs RK4 stability & error",
    description:
      "Compare Forward Euler and classical RK4 against the exact solution of Dahlquist’s test equation y' = −λy across N fixed steps.",
    courseIds: [
      "differential-equations",
      "numerical-methods",
      "programming",
      "calculus-1",
      "calculus-2",
      "calculus-3",
    ],
  },
  {
    id: "sample-size-confidence-interval",
    category: "foundational",
    chunk: "foundational-math-physics",
    title: "Standard error, 95% CI & power sample size",
    description:
      "Compute standard error, large-sample 95% CI half-width, standardized effect size (Cohen’s d), and approximate two-arm sample size for 80% power.",
    courseIds: [
      "statistics",
      "engineering-design-experimental-methods",
      "biomedical-engineering-design",
      "drug-discovery-translation",
      "systems-reliability-safety-engineering",
    ],
  },
  {
    id: "exponential-logistic-growth",
    category: "foundational",
    chunk: "foundational-math-physics",
    title: "Exponential vs logistic growth",
    description:
      "Compare unconstrained exponential growth with carrying-capacity logistic saturation, initial doubling time, inflection time, and instantaneous rate.",
    courseIds: [
      "precalculus",
      "calculus-1",
      "calculus-2",
      "differential-equations",
      "geroscience",
      "microbiology",
    ],
  },
  {
    id: "bolt-preload-shaft-torsion",
    category: "facilities-nuclear",
    chunk: "facilities-core",
    title: "Shaft torsion, twist & von Mises stress",
    description:
      "Evaluate polar moment of area, maximum torsional shear, elastic twist angle, axial stress, von Mises equivalent stress, and yield margin for a solid circular shaft.",
    courseIds: [
      "mechanical-design",
      "statics-materials",
      "mechanics-of-materials",
      "dynamics",
    ],
  },
  {
    id: "bioethics-dp-fdr-budget",
    category: "foundational",
    chunk: "foundational-chem-analytical",
    title: "Differential privacy & Bayesian FDR budget",
    description:
      "Track sequential differential-privacy composition ceilings alongside Bayesian positive predictive value (PPV) and false discovery rate (FDR).",
    courseIds: ["bioethics", "statistics", "drug-discovery-translation"],
  },
  {
    id: "biosafety-ach-bigelow-clearance",
    category: "facilities-nuclear",
    chunk: "facilities-core",
    title: "Room ACH clearance & Bigelow thermal decay",
    description:
      "Estimate well-mixed room airborne clearance times from air changes per hour (ACH) alongside isothermal Bigelow D-value log-reduction.",
    courseIds: [
      "lab-biosafety",
      "microbiology",
      "biotherapeutic-manufacturing",
    ],
  },
  {
    id: "bateman-decay-counting",
    category: "facilities-nuclear",
    chunk: "facilities-nuclear-reactor",
    title: "Bateman two-member decay & counting",
    description:
      "Track parent and daughter activities through a synthetic A → B → stable chain and integrate the expected detector counts over a counting window.",
    courseIds: [
      "nuclear-engineering",
      "nuclear-thermal-hydraulics-materials",
      "radiation-detection-measurement",
    ],
  },
  {
    id: "one-group-inhour-prompt-jump",
    category: "facilities-nuclear",
    chunk: "facilities-nuclear-reactor",
    title: "One-group inhour & prompt jump",
    description:
      "Solve the one-delayed-group inhour equation for asymptotic reactor period, prompt-jump amplitude, reactivity in dollars and sub-prompt margin.",
    courseIds: ["nuclear-engineering", "nuclear-thermal-hydraulics-materials"],
  },
  {
    id: "counting-statistics-mda",
    category: "facilities-nuclear",
    chunk: "facilities-radiation-energy",
    title: "Counting statistics & Currie MDA",
    description:
      "Compute net count rate, Poisson uncertainty, signal-to-noise ratio, Currie decision/detection limits and efficiency-corrected MDA for a synthetic counting measurement.",
    courseIds: [
      "radiation-detection-measurement",
      "lab-measurement",
      "analytical-chemistry",
    ],
  },
  {
    id: "dnbr-quality-margin",
    category: "facilities-nuclear",
    chunk: "facilities-nuclear-reactor",
    title: "Quality-dependent DNBR margin",
    description:
      "Evaluate a local equilibrium-quality, uniform and Tong-corrected CHF proxy, local DNBR, allowable heat flux and margin to a synthetic screening bound for user-supplied cumulative power and local heat flux.",
    courseIds: ["nuclear-thermal-hydraulics-materials"],
  },
  {
    id: "natural-circulation-margin",
    category: "facilities-nuclear",
    chunk: "facilities-nuclear-reactor",
    title: "Closed-loop natural-circulation margin",
    description:
      "Estimate single-phase Boussinesq loop mass flow, core temperature rise, buoyancy head, hot-leg subcooling margin and passive decay-heat capacity.",
    courseIds: ["nuclear-thermal-hydraulics-materials"],
  },
  {
    id: "decay-heat-shutdown-budget",
    category: "facilities-nuclear",
    chunk: "facilities-nuclear-reactor",
    title: "Decay-heat shutdown budget",
    description:
      "Estimate a single-exponential decay-heat proxy after shutdown, integrated removed energy, remaining energy and time to cross a declared screening threshold.",
    courseIds: [
      "nuclear-systems-integration-capstone",
      "nuclear-thermal-hydraulics-materials",
    ],
  },
  {
    id: "activation-saturation-activity",
    category: "facilities-nuclear",
    chunk: "facilities-nuclear-reactor",
    title: "Activation saturation & cooling activity",
    description:
      "Compute constant-flux activation production rate, saturation activity, build-up during irradiation and activity after a decay interval under a single-product model.",
    courseIds: [
      "nuclear-systems-integration-capstone",
      "radiation-detection-measurement",
    ],
  },
  {
    id: "fuel-pin-radial-conduction",
    category: "facilities-nuclear",
    chunk: "facilities-nuclear-reactor",
    title: "Fuel-pin radial conduction",
    description:
      "Estimate cylindrical fuel-pin volumetric heat generation, centerline temperature, mid-radius temperature, surface heat flux and margin to a declared centerline screening limit.",
    courseIds: [
      "nuclear-systems-integration-capstone",
      "nuclear-thermal-hydraulics-materials",
    ],
  },
  {
    id: "multilayer-shield-transmission",
    category: "facilities-nuclear",
    chunk: "facilities-radiation-energy",
    title: "Multilayer slab shield transmission",
    description:
      "Evaluate narrow-beam transmission through up to three slabs with layer thicknesses and linear attenuation coefficients, optional declared buildup factor, total optical depth and transmitted rate.",
    courseIds: [
      "nuclear-systems-integration-capstone",
      "radiation-detection-measurement",
    ],
  },
  {
    id: "qpcr-amplification-efficiency",
    category: "regenerative",
    chunk: "regenerative-bio",
    title: "qPCR efficiency & ΔΔCt fold-change",
    description:
      "Compute PCR amplification efficiency from a standard-curve slope, idealized exponential copy number at cycle Ct, and relative fold-change from ΔΔCt.",
    courseIds: [
      "molecular-biology",
      "genetics",
      "gene-therapy",
      "biotherapeutic-manufacturing",
      "cell-culture-stem-cell-lab",
      "molecular-oncology",
      "molecular-lab-practice",
    ],
  },
  {
    id: "viral-vector-moi-poisson",
    category: "regenerative",
    chunk: "regenerative-delivery-tissue",
    title: "Viral-vector MOI & Poisson occupancy",
    description:
      "Evaluate synthetic Poisson transduction occupancy (zero-copy, transduced, single-copy, multi-copy, and exact k-copy fractions) from multiplicity of infection (MOI).",
    courseIds: [
      "gene-therapy",
      "immunology",
      "biotherapeutic-manufacturing",
      "stem-cell-biology",
      "regenerative-medicine",
    ],
  },
  {
    id: "nanocarrier-two-compartment-pk",
    category: "regenerative",
    chunk: "regenerative-delivery-tissue",
    title: "Nanocarrier 2-compartment PK & PEG brush",
    description:
      "Evaluate a synthetic bi-exponential two-compartment mass-balance curve, total exposure AUC, terminal half-life, and Flory-scaling PEG brush regime ratio.",
    courseIds: [
      "nanomedicine",
      "pharmacology",
      "drug-discovery-translation",
      "tissue-engineered-drug-discovery",
      "biomaterials",
    ],
  },
  {
    id: "planar-2link-kinematics-jacobian",
    category: "autonomous-labs",
    chunk: "autonomous-robotics",
    title: "Planar 2-link kinematics & Jacobian",
    description:
      "Compute planar 2-DOF forward kinematics, Jacobian determinant (manipulability), radial reach, and static joint torques from an applied end-effector force.",
    courseIds: [
      "robotics",
      "robotics-mechatronics",
      "autonomous-labs-automation",
      "mechanical-design",
      "dynamics",
    ],
  },
  {
    id: "cache-amat-amdahl-roofline",
    category: "autonomous-labs",
    chunk: "autonomous-computing",
    title: "Cache AMAT, Amdahl & roofline",
    description:
      "Combine Amdahl parallel speedup, two-level cache Average Memory Access Time (AMAT), and roofline ridge-point throughput bounds.",
    courseIds: [
      "computer-architecture-embedded-systems",
      "embedded-systems",
      "digital-electronics",
      "programming",
      "numerical-methods",
    ],
  },
  {
    id: "lumped-biot-heat-exchanger",
    category: "facilities-nuclear",
    chunk: "facilities-core",
    title: "Lumped Biot transient & LMTD exchanger",
    description:
      "Evaluate the Biot number and lumped-capacitance thermal decay alongside counterflow log-mean temperature difference (LMTD) and heat duty.",
    courseIds: [
      "heat-mass-transfer",
      "thermodynamics",
      "transport",
      "chemical-engineering-foundations",
      "chemical-process-design-scale-up",
      "nuclear-thermal-hydraulics-materials",
    ],
  },
  {
    id: "euler-buckling-column-capacity",
    category: "facilities-nuclear",
    chunk: "facilities-core",
    title: "Euler column buckling & yield capacity",
    description:
      "Compute radius of gyration, slenderness ratio, ideal Euler critical buckling load and stress, and governing yield-vs-buckling capacity.",
    courseIds: [
      "construction-engineering",
      "structural-design-site-systems",
      "mechanics-of-materials",
      "statics",
      "statics-materials",
    ],
  },
  {
    id: "boltzmann-partition-quantum-well",
    category: "foundational",
    chunk: "foundational-math-physics",
    title: "Quantum well & Boltzmann 2-level system",
    description:
      "Calculate 1D infinite square-well electron energy levels alongside canonical 2-level Boltzmann partition function, excited population, and Schottky heat capacity.",
    courseIds: [
      "statistical-quantum-physics",
      "physical-chemistry",
      "general-chemistry-1",
      "biophysics",
      "materials-science",
    ],
  },
  {
    id: "optics-abbe-gaussian-snr",
    category: "foundational",
    chunk: "foundational-math-physics",
    title:
      "Microscope resolution (Abbe/Rayleigh), thin lens & fluorescence SNR",
    description:
      "Calculate diffraction-limited Abbe and Rayleigh lateral resolution, axial resolution proxy, Gaussian thin-lens image position and magnification, and fluorescence shot- plus read-noise SNR.",
    courseIds: [
      "optics-photonics-microscopy",
      "physics-em",
      "biophysics",
      "cell-biology",
    ],
  },
  {
    id: "microfluidic-poiseuille-peclet",
    category: "regenerative",
    chunk: "regenerative-delivery-tissue",
    title:
      "Microchannel Hagen–Poiseuille resistance, shear stress & Péclet mixing",
    description:
      "Compute wide-slit rectangular microchannel hydraulic resistance, Hagen–Poiseuille pressure drop, mean velocity, wall shear stress, Reynolds and Péclet numbers, and diffusive mixing length.",
    courseIds: [
      "microfluidics-lab-on-a-chip",
      "fluid-mechanics",
      "bioreactors",
      "transport",
    ],
  },
  {
    id: "bioinformatics-fba-hill-fdr",
    category: "regenerative",
    chunk: "regenerative-bio",
    title:
      "Gene-regulation Hill switch, sequence E-value & Benjamini–Hochberg FDR",
    description:
      "Evaluate cooperative Hill transcriptional activation, Karlin–Altschul sequence alignment E-value from bit-score and search space, and Benjamini–Hochberg false-discovery-rate p-value threshold.",
    courseIds: [
      "computational-biology-bioinformatics",
      "genetics",
      "molecular-biology",
      "statistics",
    ],
  },
  {
    id: "bayes-opt-gp-acquisition",
    category: "autonomous-labs",
    chunk: "autonomous-computing",
    title:
      "Bayesian optimization UCB acquisition, F1/Dice metrics & ridge shrinkage",
    description:
      "Compute Gaussian-process Upper Confidence Bound (UCB) acquisition score and standardized improvement alongside binary F1, Dice-from-IoU equivalence, and 1D ridge shrinkage.",
    courseIds: [
      "machine-learning-autonomous-science",
      "autonomous-labs-automation",
      "numerical-methods",
      "statistics",
    ],
  },
  {
    id: "electrochem-nernst-butler-volmer",
    category: "facilities-nuclear",
    chunk: "facilities-radiation-energy",
    title:
      "Electrochemical Nernst potential, cell polarization & round-trip efficiency",
    description:
      "Evaluate Nernst open-circuit EMF, linearized ohmic plus Butler–Volmer polarization voltage drop, discharge power, ohmic heating, and coulombic-voltage round-trip energy efficiency.",
    courseIds: [
      "electrochemistry-batteries-energy-storage",
      "physical-chemistry",
      "general-chemistry-2",
      "power-systems-lab-energy",
    ],
  },
  {
    id: "manufacturing-taylor-mrr-abbe",
    category: "autonomous-labs",
    chunk: "autonomous-robotics",
    title:
      "CNC cutting speed (Taylor life), MRR, roughness & Abbe/thermal error",
    description:
      "Compute Taylor tool life, rectangular milling material removal rate, ideal geometric turning surface roughness, Abbe angular offset error, and linear thermal expansion drift.",
    courseIds: [
      "precision-manufacturing-open-hardware-fabrication",
      "materials-engineering-fabrication",
      "mechanical-design",
      "engineering-design-experimental-methods",
    ],
  },
  {
    id: "synbio-rbs-toggle-burden",
    category: "regenerative",
    chunk: "regenerative-bio",
    title: "Genetic circuit Hill repression, fold-change & ribosomal burden",
    description:
      "Model cooperative Hill transcriptional repression with basal promoter leak, fold-repression dynamic range, and host ribosomal-burden growth attenuation.",
    courseIds: [
      "synthetic-biology-genetic-circuits",
      "molecular-biology",
      "computational-biology-bioinformatics",
      "bioreactors",
    ],
  },
  {
    id: "hvac-cleanroom-ach-psychrometrics",
    category: "facilities-nuclear",
    chunk: "facilities-core",
    title: "Cleanroom particle decay (ACH/HEPA), envelope load & ERV recovery",
    description:
      "Compute HEPA-adjusted airborne particle decay rate, remaining particle fraction, 99% clean-up time, conductive envelope heat load, net sensible ventilation load, and energy-recovery ventilator (ERV) savings.",
    courseIds: [
      "hvac-cleanrooms-environmental-control",
      "construction-engineering",
      "agriculture-construction-habitats",
      "lab-biosafety",
      "heat-mass-transfer",
    ],
  },
  {
    id: "semiconductor-pn-mosfet-lithography",
    category: "autonomous-labs",
    chunk: "autonomous-computing",
    title: "MOSFET saturation transfer & Rayleigh lithography resolution",
    description:
      "Compute long-channel MOSFET saturation drain current and transconductance alongside Rayleigh photolithography minimum half-pitch and depth of focus.",
    courseIds: [
      "semiconductor-devices-photonics-microfabrication",
      "analog-electronics",
      "digital-electronics",
      "optics-photonics-microscopy",
      "materials-science",
    ],
  },
  {
    id: "protein-folding-spr-library",
    category: "regenerative",
    chunk: "regenerative-bio",
    title: "Protein thermal folding, SPR binding affinity & library coverage",
    description:
      "Compute two-state thermal folding stability and folded fraction alongside SPR dissociation constant, equilibrium ligand occupancy, and Poisson directed-evolution library coverage.",
    courseIds: [
      "protein-engineering-structural-bioinformatics",
      "biochemistry",
      "biophysics",
      "synthetic-biology-genetic-circuits",
      "medicinal-chemistry",
    ],
  },
  {
    id: "vision-stereo-depth-ransac",
    category: "autonomous-labs",
    chunk: "autonomous-computing",
    title: "Stereo vision disparity, depth uncertainty & RANSAC trials",
    description:
      "Compute rectified stereo pixel disparity, quadratic standoff depth uncertainty, lateral pixel footprint, and minimum RANSAC iterations for a target confidence probability.",
    courseIds: [
      "computer-vision-perception-autonomous-robotics",
      "robotics-mechatronics",
      "autonomous-labs-automation",
      "optics-photonics-microscopy",
      "machine-learning-autonomous-science",
    ],
  },
  {
    id: "water-ro-osmotic-uv-disinfection",
    category: "facilities-nuclear",
    chunk: "facilities-core",
    title: "Reverse osmosis permeate flux & UV-C Chick–Watson disinfection",
    description:
      "Compute concentration-polarized membrane-wall osmotic pressure, net driving pressure, reverse osmosis permeate flux, and UV-C Chick–Watson log10 inactivation and percent reduction.",
    courseIds: [
      "water-resources-closed-loop-environmental-engineering",
      "fluid-mechanics",
      "chemical-engineering-foundations",
      "hvac-cleanrooms-environmental-control",
      "agriculture-construction-habitats",
    ],
  },
  {
    id: "imaging-ct-mri-ultrasound-snr",
    category: "regenerative",
    chunk: "regenerative-delivery-tissue",
    title:
      "Biomedical imaging: CT Hounsfield, MRI Ernst angle & ultrasound reflection",
    description:
      "Compute CT Hounsfield Units and Beer–Lambert X-ray transmission, spoiled gradient-echo (SPGR) MRI Ernst angle and relative steady-state signal, and normal-incidence ultrasound intensity reflection and transmission.",
    courseIds: [
      "biomedical-imaging-medical-physics-diagnostics",
      "optics-photonics-microscopy",
      "radiation-detection-measurement",
      "biophysics",
      "signals-and-systems",
    ],
  },
  {
    id: "power-buck-mosfet-bldc-drive",
    category: "autonomous-labs",
    chunk: "autonomous-robotics",
    title: "Buck converter ripple, MOSFET switching loss & thermal margin",
    description:
      "Compute ideal buck duty cycle, inductor peak-to-peak current ripple and CCM/DCM margin, high-side MOSFET conduction and switching power losses, and steady-state junction temperature margin.",
    courseIds: [
      "power-electronics-motor-drives-actuation",
      "power-systems-lab-energy",
      "analog-electronics",
      "robotics-mechatronics",
      "circuits-2",
    ],
  },
  {
    id: "catalysis-thiele-effectiveness-breakthrough",
    category: "facilities-nuclear",
    chunk: "facilities-core",
    title:
      "Catalyst Thiele modulus, Weisz–Prater criterion & packed-bed breakthrough",
    description:
      "Compute spherical catalyst pellet Thiele modulus, internal effectiveness factor, observable Weisz–Prater diffusion parameter, and ideal stoichiometric fixed-bed adsorption breakthrough time.",
    courseIds: [
      "chemical-reaction-engineering-catalysis-separations",
      "chemical-engineering-foundations",
      "chemical-process-design-scale-up",
      "heat-mass-transfer",
      "physical-chemistry",
    ],
  },
  {
    id: "epigenetics-methylation-gompertz-clock",
    category: "regenerative",
    chunk: "regenerative-bio",
    title:
      "Epigenetic methylation confounding, maintenance drift & Gompertz MRDT",
    description:
      "Compute bulk tissue CpG methylation beta-value and cell-composition confounding shift, uncompensated maintenance-fidelity drift across cell divisions, and Gompertz Mortality Rate Doubling Time (MRDT).",
    courseIds: [
      "epigenetics-multiomics-aging-biomarkers",
      "geroscience",
      "computational-biology-bioinformatics",
      "molecular-biology",
      "genetics",
    ],
  },
  {
    id: "cryo-vitrification-warming-osmotic",
    category: "regenerative",
    chunk: "regenerative-delivery-tissue",
    title:
      "Cryobiology: Boyle–van ’t Hoff osmosis, vitrification margin & nanowarming",
    description:
      "Compute Boyle–van ’t Hoff equilibrium cell volume, vitrification critical cooling and warming rate margins, and spherical volumetric nanowarming thermal gradients.",
    courseIds: [
      "cryobiology-biopreservation-low-temperature-biophysics",
      "cell-culture-practice",
      "biophysics",
      "regenerative-medicine",
    ],
  },
  {
    id: "mass-spec-quadrupole-tof-resolution",
    category: "foundational",
    chunk: "foundational-chem-analytical",
    title:
      "Mass spectrometry: TOF flight time, quadrupole Mathieu q & resolving power",
    description:
      "Compute linear TOF drift time, quadrupole RF stability parameter Mathieu q and low-mass cutoff, FWHM resolving power, and ppm mass accuracy.",
    courseIds: [
      "mass-spectrometry-proteomics-bioanalytical-instrumentation",
      "analytical-chemistry",
      "biochemistry",
      "physics-em",
      "organic-chemistry",
    ],
  },
  {
    id: "control-lqr-kalman-mpc-horizon",
    category: "autonomous-labs",
    chunk: "autonomous-robotics",
    title:
      "Optimal control: scalar DARE LQR, steady-state Kalman gain & decay horizon",
    description:
      "Solve the discrete-time scalar algebraic Riccati equation (DARE) for steady-state LQR gain and closed-loop pole, compute steady-state Kalman gain and posterior variance, and compare Q/R decay horizons.",
    courseIds: [
      "optimal-control-state-estimation-robot-manipulation",
      "feedback-control",
      "robotics-mechatronics",
      "computer-vision-perception-autonomous-robotics",
    ],
  },
  {
    id: "plasma-lawson-vacuum-conductance",
    category: "facilities-nuclear",
    chunk: "facilities-radiation-energy",
    title:
      "Plasma physics: Debye length, Lawson triple product & UHV pump-down",
    description:
      "Compute electron Debye length, D–T Lawson triple-product ignition ratio, series effective pumping speed, outgassing base pressure, and UHV exponential pump-down pressure.",
    courseIds: [
      "plasma-physics-fusion-vacuum-cryogenic-systems",
      "nuclear-engineering",
      "nuclear-thermal-hydraulics-materials",
      "thermodynamics",
    ],
  },
  {
    id: "neuro-hodgkin-huxley-cable-length",
    category: "regenerative",
    chunk: "regenerative-bio",
    title: "Neuronal cable length, time constant & conduction velocity",
    description:
      "Compute passive dendritic cable length constant λ, membrane time constant τ_m, electrotonic voltage attenuation V(x)/V₀, and unmyelinated vs. myelinated conduction velocity scaling.",
    courseIds: [
      "quantitative-neuroscience-neural-engineering",
      "physiology",
      "biophysics",
    ],
  },
  {
    id: "algo-complexity-amdahl-roofline-queue",
    category: "autonomous-labs",
    chunk: "autonomous-computing",
    title: "Parallel scaling (Amdahl), roofline throughput & M/M/1 queue",
    description:
      "Evaluate Amdahl parallel speedup, roofline attainable GFLOP/s and ridge intensity, and single-server M/M/1 autonomous-lab job queue utilization, mean waiting time, and response time.",
    courseIds: [
      "algorithms-data-structures-scientific-software",
      "programming",
      "autonomous-labs-automation",
      "computer-architecture-embedded-systems",
    ],
  },
  {
    id: "rf-smith-vswr-friis-link-budget",
    category: "foundational",
    chunk: "foundational-math-physics",
    title: "RF impedance mismatch (Γ, VSWR, return loss) & Friis noise cascade",
    description:
      "Compute complex load reflection magnitude |Γ|, VSWR, return loss, mismatch transmission efficiency, and two-stage cascaded Friis noise factor and noise figure.",
    courseIds: [
      "rf-microwave-electromagnetics-antennas",
      "physics-em",
      "analog-electronics",
      "biomedical-imaging-medical-physics-diagnostics",
    ],
  },
  {
    id: "fea-cfd-mesh-gci-cfl-peclet",
    category: "foundational",
    chunk: "foundational-math-physics",
    title: "Mesh convergence (GCI), advective CFL & cell Péclet number",
    description:
      "Evaluate Richardson extrapolation Grid Convergence Index (GCI₂₁), advective Courant–Friedrichs–Lewy (CFL) stability number, and finite-volume cell Péclet number (Pe_c).",
    courseIds: [
      "computational-mechanics-fem-cfd-multiphysics",
      "numerical-methods",
      "fluid-mechanics",
      "mechanics-of-materials",
      "heat-mass-transfer",
    ],
  },
  {
    id: "pkpd-two-compartment-emax",
    category: "regenerative",
    chunk: "regenerative-delivery-tissue",
    title: "Two-compartment PK & Hill Emax pharmacodynamics",
    description:
      "Solve exact linear two-compartment IV bolus macro constants (α, β), terminal half-life, steady-state volume, AUC₀→∞, central concentration C₁(t), and Hill Emax effect for a synthetic probe.",
    courseIds: [
      "systems-pharmacology-pkpd-drug-metabolism",
      "pharmacology",
      "medicinal-chemistry",
      "nanomedicine",
      "geroscience",
    ],
  },
  {
    id: "flow-cytometry-compensation-poisson",
    category: "regenerative",
    chunk: "regenerative-bio",
    title: "Flow cytometry stain index, spillover & droplet Poisson loading",
    description:
      "Compute fluorophore stain index, two-channel fluorescence spillover compensation, and single-cell droplet Poisson empty, singlet, multiplet, and occupied-multiplet fractions.",
    courseIds: [
      "flow-cytometry-single-cell-spatial-omics",
      "cell-biology",
      "immunology",
      "optics-photonics-microscopy",
      "epigenetics-multiomics-aging-biomarkers",
    ],
  },
  {
    id: "rtos-rms-edf-schedulability-jitter",
    category: "autonomous-labs",
    chunk: "autonomous-computing",
    title: "RTOS RMS/EDF schedulability, exact RTA & ring-buffer headroom",
    description:
      "Evaluate total CPU utilization against the Liu–Layland RMS bound and EDF ceiling, compute exact worst-case response times R₁ and R₂ with priority-inversion blocking, and estimate ring-buffer overrun headroom.",
    courseIds: [
      "operating-systems-realtime-distributed-lab-computing",
      "embedded-systems",
      "computer-architecture-embedded-systems",
      "algorithms-data-structures-scientific-software",
      "autonomous-labs-automation",
    ],
  },
  {
    id: "hydrogel-flory-rehner-bioink-shear",
    category: "regenerative",
    chunk: "regenerative-delivery-tissue",
    title:
      "Hydrogel mesh size, DLP photopolymer cure depth & bioink wall shear",
    description:
      "Estimate hydrogel volumetric swelling ratio and Canal–Peppas mesh size, Beer–Lambert DLP photopolymerization cure depth, and power-law/Herschel–Bulkley bioprinting nozzle wall shear rate and shear stress.",
    courseIds: [
      "polymer-science-hydrogels-biofabrication-3d-printing",
      "biomaterials",
      "materials-engineering-fabrication",
      "fluid-mechanics",
      "bioreactors",
    ],
  },
  {
    id: "uncertainty-propagation-sigfigs",
    category: "foundational",
    chunk: "foundational-math-physics",
    title: "Measurement uncertainty propagation & reporting",
    description:
      "Propagate independent standard uncertainties through a power-law product, split each input's variance share, and report the combined and expanded (k = 2) uncertainty.",
    courseIds: [
      "lab-measurement",
      "engineering-design-experimental-methods",
      "general-chemistry-1",
      "physics-mechanics",
    ],
  },
  {
    id: "bioreactor-kla-otr",
    category: "regenerative",
    chunk: "regenerative-delivery-tissue",
    title: "Bioreactor kLa oxygen transfer & uptake balance",
    description:
      "Estimate the volumetric oxygen mass-transfer coefficient from the Van ’t Riet power-per-volume and superficial-gas-velocity correlation, then compare oxygen transfer with cell oxygen uptake and size the agitation needed to hold a target cell density.",
    courseIds: [
      "bioreactors",
      "biotherapeutic-manufacturing",
      "cell-culture-practice",
      "chemical-engineering-foundations",
    ],
  },
  {
    id: "servo-actuator-torque-inertia",
    category: "autonomous-labs",
    chunk: "autonomous-robotics",
    title: "Servo sizing: reflected inertia, peak & RMS torque",
    description:
      "Reflect load inertia through a gearbox, compare it with motor inertia, and size peak, cruise, deceleration and RMS torque for a trapezoidal move with a dwell.",
    courseIds: [
      "robotics-mechatronics",
      "robotics",
      "power-electronics-motor-drives-actuation",
      "precision-manufacturing-open-hardware-fabrication",
    ],
  },
  {
    id: "pv-array-battery-autonomy",
    category: "facilities-nuclear",
    chunk: "facilities-radiation-energy",
    title: "PV array yield & battery autonomy sizing",
    description:
      "Convert array rating, peak sun hours and derating into daily and annual energy yield, then size usable battery energy, autonomy days and the array needed to close the daily load gap.",
    courseIds: [
      "power-systems-lab-energy",
      "electrochemistry-batteries-energy-storage",
      "water-resources-closed-loop-environmental-engineering",
      "agriculture-construction-habitats",
    ],
  },
];

export function studyToolCategoryForId(id: string): StudyToolCategory | null {
  return studyToolCatalog.find((item) => item.id === id)?.category ?? null;
}

export function studyToolsForCourse(courseId: string): StudyToolMeta[] {
  return studyToolCatalog.filter((tool) => tool.courseIds.includes(courseId));
}
