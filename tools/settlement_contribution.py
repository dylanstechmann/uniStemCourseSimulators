#!/usr/bin/env python3
"""Settlement-001 curriculum-hours & zone-coverage mapper and contribution emitter.

AI-assisted personal hobby and learning prototype. Reads declared course manifests
under ``content/courses/*/course.json``, maps every authored partial course package
to a primary ``settlement-001`` zone without double-counting, computes per-zone
synthetic training hours over the scenario horizon, and emits a canonical
``settlement-contribution/1`` JSON artifact for ``uniStemCourseSimulators``
(zone ``training-center``).

All quantities are synthetic and illustrative. Every course package remains
partial, unreviewed, and formative-only (``workload.estimated_total_hours`` is
currently ``null`` / unmeasured in all manifests). No academic credit,
accreditation, university equivalency, course completion, sustainability,
physical, habitation, life-support, clinical, biological, agronomic, or
construction readiness is claimed. ``BG-001..015`` remain UNRESOLVED and
``sustainability`` remains ``not_assessed``.
"""

from __future__ import annotations

import argparse
from decimal import Decimal
import hashlib
import json
import math
from pathlib import Path
import sys
from typing import Any

SCENARIO_SCHEMA = "settlement-scenario/1"
CONTRIBUTION_SCHEMA = "settlement-contribution/1"
EXPECTED_SCENARIO_ID = "settlement-001"
EXPECTED_SCENARIO_SHA256 = "7f0afd3e4553a3ba2560fba8256aba6ba68c4c8fb0c75b495e51cb2317f73e00"

# Frozen Phase 2 snapshot pinned by habitat-resource-sandbox commit ea23ff22.
FROZEN_PHASE2_CONTRIBUTION_SHA256 = (
    "1bdfdeba1080934a0c42df7090ee28809a0f5496128a38c64aadd08d0cec53f3"
)
FROZEN_PHASE2_CONTRIBUTION_BYTES = 7931
FROZEN_PHASE2_LESSON_COUNT = 738
FROZEN_PHASE2_CREW_HOURS_PER_DAY = Decimal("24.6")
FROZEN_PHASE2_ELECTRICITY_KWH_PER_DAY = Decimal("3.69")

REPO_ID = "uniStemCourseSimulators"
ZONE_ID = "training-center"

# Explicitly declared synthetic planning assumptions (used only when manifest
# workload.estimated_total_hours is null / unmeasured).
SYNTHETIC_HOURS_PER_LESSON = Decimal("1.0")
COHORT_PASSES_PER_HORIZON = Decimal("1")
WORKSTATION_KW_PER_ACTIVE_LEARNER = Decimal("0.15")

GENERATED_BY_CMD = (
    "python3 tools/settlement_contribution.py emit "
    "--out examples/settlement-001/contribution.json"
)

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SCENARIO_PATH = REPO_ROOT / "examples" / "settlement-001" / "scenario.json"
DEFAULT_CONTRIBUTION_PATH = REPO_ROOT / "examples" / "settlement-001" / "contribution.json"

VALID_DIRECTIONS = frozenset({"demand", "supply"})
VALID_RESOURCE_STATUSES = frozenset({"derived", "declared_assumption", "not_assessed"})
VALID_SERVICE_DIRECTIONS = frozenset({"provides", "needs"})
VALID_SERVICE_STATUSES = frozenset(
    {"derived", "declared_assumption", "not_assessed", "evidence_only", "planned"}
)

# Exhaustive partition of every authored course package in content/courses/ to a
# single primary settlement-001 zone (preventing double-counting across zones),
# plus informational secondary_zones for interdisciplinary cross-coverage.
COURSE_ZONE_MAPPING: dict[str, dict[str, Any]] = {
    # life-support (habitat-resource-sandbox)
    "chemical-engineering-foundations": {
        "primary_zone": "life-support",
        "secondary_zones": ("bio-lab",),
        "rationale": "Material and energy balance foundations supporting closed-loop utility ledgers.",
    },
    "chemical-process-design-scale-up": {
        "primary_zone": "life-support",
        "secondary_zones": ("fabrication-yard",),
        "rationale": "Process design, recovery, and scale-up fundamentals for utility and recycling loops.",
    },
    "nuclear-engineering": {
        "primary_zone": "life-support",
        "secondary_zones": ("fabrication-yard",),
        "rationale": (
            "First-principles fission energy conservation, decay-heat thermal budgets, and "
            "radiation-shielding attenuation models support closed-loop high-density habitat "
            "power and shielding energy ledgers, with secondary radiation-damage DPA alignment "
            "to structural alloy selection in fabrication-yard."
        ),
    },
    "radiation-detection-measurement": {
        "primary_zone": "life-support",
        "secondary_zones": ("fabrication-yard",),
        "rationale": (
            "Synthetic radiation detection, counting statistics, gamma spectroscopy, dead-time "
            "and Currie detection-limit models support closed-loop habitat radiation monitoring, "
            "decay-heat proxy budgets and shielding verification ledgers, with secondary detector "
            "and shield-material screening alignment to fabrication-yard."
        ),
    },
    "power-systems-lab-energy": {
        "primary_zone": "life-support",
        "secondary_zones": ("robotics-bay", "fabrication-yard", "farm"),
        "rationale": (
            "Models three-phase AC distribution, power electronics/inverters, solar-plus-storage "
            "N-1 outage autonomy, protection coordination, and facility CHP thermal recovery "
            "budgets supporting life-support power/thermal infrastructure alongside robotics-bay, "
            "fabrication-yard, and farm energy loads."
        ),
    },
    "thermodynamics": {
        "primary_zone": "life-support",
        "secondary_zones": ("fabrication-yard", "bio-lab"),
        "rationale": (
            "Macroscopic energy/entropy balances, exergy, psychrometrics, and thermodynamic cycle "
            "efficiency underpin closed-loop life-support power and thermal-management budgets."
        ),
    },
    "transport": {
        "primary_zone": "life-support",
        "secondary_zones": ("bio-lab", "neonatal-support-research"),
        "rationale": "Thermodynamics, fluid flow, heat transfer, and oxygen diffusion-reaction modeling.",
    },
    "systems-reliability-safety-engineering": {
        "primary_zone": "life-support",
        "secondary_zones": ("fabrication-yard", "robotics-bay", "bio-lab"),
        "rationale": (
            "Reliability, availability, maintainability and safety evidence analysis supports "
            "facility/life-support utility assurance, fabrication-yard equipment assurance, "
            "robotics-bay automation safety evidence and bio-lab quality/equipment assurance, "
            "with explicit non-certification and non-release limits."
        ),
    },
    # farm (rural-florida-agriculture)
    "agriculture-construction-habitats": {
        "primary_zone": "farm",
        "secondary_zones": (
            "life-support",
            "fabrication-yard",
            "gene-editing-evidence",
            "drone-ops",
            "robotics-bay",
        ),
        "rationale": (
            "Interdisciplinary survey anchored in controlled-environment agriculture, PPFD/DLI "
            "lighting, farm dispatch/recovery, closed-loop habitat balances, and BG-001..015 gates."
        ),
    },
    # fabrication-yard (open-construction-equipment)
    "construction-engineering": {
        "primary_zone": "fabrication-yard",
        "secondary_zones": ("life-support", "farm"),
        "rationale": (
            "Construction engineering covers structural framing, shallow foundations, cementitious "
            "durability, modular prefabrication tolerances, rigging stability, site hydrology, and "
            "building-envelope balances supporting fabrication-yard staging and facility envelopes."
        ),
    },
    "materials-engineering-fabrication": {
        "primary_zone": "fabrication-yard",
        "secondary_zones": ("robotics-bay",),
        "rationale": "Fabrication material selection, tolerances, and release-evidence review.",
    },
    "materials-science": {
        "primary_zone": "fabrication-yard",
        "secondary_zones": ("bio-lab",),
        "rationale": "Structure-property relationships and material behavior for workshop fabrication.",
    },
    "statics-materials": {
        "primary_zone": "fabrication-yard",
        "secondary_zones": ("life-support",),
        "rationale": "Equilibrium, conceptual load paths, stress, strain, and structural mechanics.",
    },
    # robotics-bay (humanoid-robotics)
    "autonomous-labs-automation": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("bio-lab", "drone-ops"),
        "rationale": (
            "Automated gantry kinematics, fluid-handling robotics, fail-closed watchdog interlocks, "
            "and open-hardware BOM/calibration models anchor robotics-bay benchtop automation while "
            "supporting bio-lab assay workflows and drone-ops closed-loop sensing/telemetry patterns."
        ),
    },
    "circuits": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("drone-ops", "life-support"),
        "rationale": "Electrical circuits, power conditioning, and instrumentation for robotic actuators.",
    },
    "computer-architecture-embedded-systems": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("drone-ops", "fabrication-yard"),
        "rationale": (
            "Deterministic processor architectures, DMA I/O interfaces, real-time scheduling, and "
            "fault-containment timing bounds directly anchor embedded controller infrastructure in "
            "the robotics bay, with secondary relevance to flight/drone avionics timing and "
            "fabrication-cell controllers."
        ),
    },
    "robotics": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("fabrication-yard", "drone-ops"),
        "rationale": "Kinematics, dynamics, mechatronics, and shared-workspace robotics audits.",
    },
    # drone-ops (follow-me-drone-agent, aerial-workload-study)
    "programming": {
        "primary_zone": "drone-ops",
        "secondary_zones": ("robotics-bay", "medical-research"),
        "rationale": "Scientific programming, numerical methods, and deterministic telemetry auditing.",
    },
    "signals-control": {
        "primary_zone": "drone-ops",
        "secondary_zones": ("robotics-bay", "life-support"),
        "rationale": "Signals, sampling, stability, and feedback control for autonomous aerial flight.",
    },
    # bio-lab (bioprinting-workbench, organoid-oxygen-lab, organoid-phenotyping)
    "analytical-chemistry": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("farm", "life-support", "medical-research"),
        "rationale": (
            "Calibration, uncertainty propagation, spectroscopy, chromatography, and spike-recovery "
            "QA/QC directly anchor analytical bio-lab assay workflows while supporting "
            "environmental/life-support monitoring."
        ),
    },
    "biomaterials": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("medical-research",),
        "rationale": "Scaffold materials, hydrogels, and tissue-engineering construct foundations.",
    },
    "biophysics": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("medical-research", "training-center"),
        "rationale": "Quantitative molecular, membrane, single-molecule, and optical biophysics foundations supporting bio-lab metrology and research design.",
    },
    "bioreactors": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("life-support",),
        "rationale": "Oxygen transfer (kLa), perfusion culture, and bioreactor mass balances.",
    },
    "cell-culture-practice": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("medical-research",),
        "rationale": "Aseptic culture concepts, hemocytometry, passaging, and contamination checks.",
    },
    "cellular-biomechanics": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("medical-research",),
        "rationale": "Cell/tissue mechanics, adhesion, and mechanobiology of engineered constructs.",
    },
    "lab-biosafety": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("gene-editing-evidence", "medical-research"),
        "rationale": "Biosafety cabinet concepts, autoclave validation, and exposure response literacy.",
    },
    "lab-measurement": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("farm", "medical-research"),
        "rationale": "Volumetric/gravimetric verification, dilution arithmetic, and solution preparation.",
    },
    "lab-quality-systems": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("medical-research", "gene-editing-evidence"),
        "rationale": (
            "Quality-system documentation, equipment qualification and calibration, QC rules, "
            "deviations, CAPA and competency evidence anchor bio-lab laboratory practice while "
            "informing medical-research evidence governance and gene-editing-evidence documentation "
            "boundaries."
        ),
    },
    "stem-cell-biology": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("medical-research", "gene-editing-evidence"),
        "rationale": (
            "Quantitative potency, Markov branching, niche drift, single-cell RNA velocity, and "
            "genomic stability modeling anchor experimental bio-lab lineage verification while "
            "informing medical-research and gene-editing evidence boundaries."
        ),
    },
    # gene-editing-evidence (base-editing-evidence)
    "biochemistry": {
        "primary_zone": "gene-editing-evidence",
        "secondary_zones": ("bio-lab", "medical-research"),
        "rationale": "Enzymes, nucleic-acid biochemistry, and metabolic mechanisms underlying editing.",
    },
    "genetics": {
        "primary_zone": "gene-editing-evidence",
        "secondary_zones": ("medical-research", "farm"),
        "rationale": "Genetics, genomics, variant interpretation, and experimental controls.",
    },
    "molecular-biology": {
        "primary_zone": "gene-editing-evidence",
        "secondary_zones": ("bio-lab", "medical-research"),
        "rationale": (
            "Focuses on quantitative genome organization, nucleic-acid hybridization, "
            "transcriptional/CRISPRi perturbation energetics, and causal-vs-associative assay "
            "evidence while keeping clinical translation and dosing out of scope."
        ),
    },
    # medical-research (regen-workbench, iris-color-without-contacts)
    "cell-biology": {
        "primary_zone": "medical-research",
        "secondary_zones": ("bio-lab", "gene-editing-evidence"),
        "rationale": "Foundational cell and molecular biology for regenerative and pharmacological studies.",
    },
    "geroscience": {
        "primary_zone": "medical-research",
        "secondary_zones": ("bio-lab",),
        "rationale": "Aging biology, regenerative hypotheses, and translational evidence limits.",
    },
    "immunology": {
        "primary_zone": "medical-research",
        "secondary_zones": ("bio-lab", "gene-editing-evidence"),
        "rationale": (
            "Quantitative immune recognition, effector clearance, tolerance thresholds, and "
            "immunometric assay identifiability anchor biomedical research models while supporting "
            "bio-lab metrology and gene/cell evidence synthesis."
        ),
    },
    "nanomedicine": {
        "primary_zone": "medical-research",
        "secondary_zones": ("bio-lab",),
        "rationale": "Quantitative nanomedicine, colloidal stealth, transport hindrance, synthetic metrology, and non-clinical compartmental mass-balance modeling supporting medical-research and bio-lab tracks.",
    },
    "regenerative-medicine": {
        "primary_zone": "medical-research",
        "secondary_zones": ("bio-lab", "neonatal-support-research"),
        "rationale": (
            "Regenerative Medicine models parenchymal tissue-repair dynamics, oxygen/vascular "
            "transport ceilings, immune encapsulation, and organ-module functional surrogates "
            "supporting medical-research capability with secondary alignment to bio-lab and "
            "neonatal-support-research."
        ),
    },
    "statistics": {
        "primary_zone": "medical-research",
        "secondary_zones": ("farm", "gene-editing-evidence", "drone-ops"),
        "rationale": "Biostatistics, experimental design, uncertainty, and reproducible evidence appraisal.",
    },
    # neonatal-support-research (artificial-womb-models)
    "physiology": {
        "primary_zone": "neonatal-support-research",
        "secondary_zones": ("medical-research",),
        "rationale": "Human physiology, homeostatic feedback, gas exchange, and perfusion concepts.",
    },
    # training-center (shared foundational STEM core serving all zones)
    "calculus-1": {
        "primary_zone": "training-center",
        "secondary_zones": (),
        "rationale": "Shared foundational differential and integral calculus across all technical zones.",
    },
    "calculus-2": {
        "primary_zone": "training-center",
        "secondary_zones": (),
        "rationale": "Shared foundational integration, series, and modeling methods.",
    },
    "calculus-3": {
        "primary_zone": "training-center",
        "secondary_zones": ("robotics-bay", "drone-ops"),
        "rationale": "Shared multivariable and vector calculus for fields, mechanics, and kinematics.",
    },
    "differential-equations": {
        "primary_zone": "training-center",
        "secondary_zones": ("life-support", "drone-ops", "bio-lab"),
        "rationale": "Shared dynamical-systems modeling for living and engineered processes.",
    },
    "general-chemistry-1": {
        "primary_zone": "training-center",
        "secondary_zones": ("life-support", "farm"),
        "rationale": "Shared stoichiometry, bonding, and chemical foundations.",
    },
    "general-chemistry-2": {
        "primary_zone": "training-center",
        "secondary_zones": ("life-support", "bio-lab"),
        "rationale": "Shared equilibria, acid-base buffers, kinetics, and electrochemistry.",
    },
    "linear-algebra": {
        "primary_zone": "training-center",
        "secondary_zones": ("robotics-bay", "drone-ops"),
        "rationale": "Shared matrix algebra, coordinate frames, and linear systems for modeling.",
    },
    "organic-chemistry": {
        "primary_zone": "training-center",
        "secondary_zones": ("bio-lab", "medical-research"),
        "rationale": "Shared organic structure and reactivity supporting life-science courses.",
    },
    "organic-chemistry-2": {
        "primary_zone": "training-center",
        "secondary_zones": ("bio-lab", "medical-research"),
        "rationale": (
            "Foundational second-semester synthetic, mechanistic, catalytic, and spectroscopic "
            "training assigned to training-center with analytical and chemical-synthesis support "
            "for bio-lab and medical-research."
        ),
    },
    "physics-em": {
        "primary_zone": "training-center",
        "secondary_zones": ("robotics-bay", "life-support"),
        "rationale": "Shared electricity and magnetism foundations supporting circuits and power systems.",
    },
    "physics-mechanics": {
        "primary_zone": "training-center",
        "secondary_zones": ("fabrication-yard", "robotics-bay"),
        "rationale": "Shared classical mechanics, energy, and momentum foundations.",
    },
    # Wave 3 promoted and net-new courses
    "precalculus": {
        "primary_zone": "training-center",
        "secondary_zones": ("fabrication-yard", "robotics-bay"),
        "rationale": "Precalculus and Quantitative Foundations anchors quantitative readiness across training-center algebraic/trigonometric modeling, fabrication-yard conic/vector geometry, and robotics-bay kinematics and harmonic signal scaling.",
    },
    "numerical-methods": {
        "primary_zone": "training-center",
        "secondary_zones": ("robotics-bay", "life-support"),
        "rationale": "Error analysis, direct/iterative linear solvers, quadrature, ODE integration, FFT, and finite-difference PDE discretization support training-center algorithm verification, robotics-bay trajectory/control solvers, and life-support transport/thermal models.",
    },
    "statics": {
        "primary_zone": "fabrication-yard",
        "secondary_zones": ("robotics-bay", "training-center"),
        "rationale": "Engineering statics establishes the force, moment, truss, frame, friction, and stability equilibrium calculations required before structural fabrication, robotic mechanism rigging, and foundational mechanical engineering training.",
    },
    "dynamics": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("drone-ops", "fabrication-yard"),
        "rationale": "Engineering Dynamics underpins actuator-driven manipulator kinematics/kinetics in the robotics-bay, multi-axis trajectory/gyroscopic stability in drone-ops, and impact/vibration isolation in the fabrication-yard.",
    },
    "mechanics-of-materials": {
        "primary_zone": "fabrication-yard",
        "secondary_zones": ("robotics-bay", "life-support"),
        "rationale": "Axial, torsional, bending, combined-load stress analysis, and buckling margins across fabrication-yard components, robotics-bay linkages, and life-support conduits.",
    },
    "fluid-mechanics": {
        "primary_zone": "life-support",
        "secondary_zones": ("fabrication-yard", "drone-ops"),
        "rationale": "Hydrostatics, control-volume balances, dimensional analysis, pipe networks, boundary layers, and compressible/drag modeling anchor life-support fluid loops while supporting fabrication-yard test rigs and drone-ops aerodynamics.",
    },
    "heat-mass-transfer": {
        "primary_zone": "life-support",
        "secondary_zones": ("fabrication-yard", "bio-lab"),
        "rationale": "Conduction, convection, radiation, heat-exchanger effectiveness, and diffusive mass transfer directly govern closed-loop life-support thermal/environmental systems while supporting fabrication-yard thermal processes and bio-lab transport.",
    },
    "circuits-1": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("fabrication-yard", "training-center"),
        "rationale": "Electrical Circuits I builds first-principles resistive, op-amp, transient, and AC power-interface analysis directly supporting robotics power/actuation harnesses, fabrication test benches, and foundational electrical engineering training.",
    },
    "circuits-2": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("drone-ops", "bio-lab"),
        "rationale": "Extends circuit analysis to AC three-phase power, magnetic coupling, Laplace dynamics, active filters, two-port interfaces, and harmonic distortion for robotics power/filtering, drone avionics, and instrumentation.",
    },
    "analog-electronics": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("bio-lab", "drone-ops"),
        "rationale": "Analog electronics provides transistor-level amplification, active filtering, feedback compensation, and low-noise sensor front-end modeling across robotic actuator drivers, laboratory instrumentation, and aerial telemetry receivers.",
    },
    "digital-electronics": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("drone-ops", "training-center"),
        "rationale": "Combinational/sequential logic, CMOS timing closure, FSM synthesis, and CDC synchronizers underpin robotic actuator/sensor digital controllers and drone-ops avionics timing interfaces alongside core ECE training.",
    },
    "signals-and-systems": {
        "primary_zone": "drone-ops",
        "secondary_zones": ("robotics-bay", "medical-research"),
        "rationale": "Signals and Systems builds CT/DT LTI convolution, Fourier/FFT spectral analysis, Nyquist sampling, Laplace/Z-transform stability, and anti-aliasing budgeting supporting drone-ops telemetry/filtering, robotics-bay sensor conditioning, and biomedical signal acquisition.",
    },
    "feedback-control": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("drone-ops", "life-support"),
        "rationale": "PID, root-locus, Bode/Nyquist stability margins, and state-space feedback control anchor robotic actuator loops while supporting drone-ops flight stabilization and life-support process regulation.",
    },
    "instrumentation-and-sensors": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("robotics-bay", "life-support"),
        "rationale": "Transducer physics, bridge/lock-in conditioning, quantization, noise budgets, and calibration uncertainty anchor bio-lab analytical instrumentation while supporting robotics-bay and life-support sensing.",
    },
    "embedded-systems": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("drone-ops", "life-support"),
        "rationale": "Embedded microcontroller timing, peripheral buses, ADCs, and RTOS scheduling directly govern robotic actuator loops, drone telemetry/CAN links, and life-support watchdog/duty-cycled sensor nodes.",
    },
    "mechanical-design": {
        "primary_zone": "fabrication-yard",
        "secondary_zones": ("robotics-bay", "drone-ops"),
        "rationale": "Fatigue life, bolted/welded joints, shafting, bearings, gears, tolerance stacks, and FMEA design margins anchor fabrication-yard machine design and support robotics-bay and drone-ops structural hardware.",
    },
    "robotics-mechatronics": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("drone-ops", "fabrication-yard"),
        "rationale": "Integrates 3D kinematics, manipulator dynamics, electromechanical actuation, feedback control, and EKF localization for robotic manipulation bays with secondary transfer to aerial autonomy and fabrication workcells.",
    },
    "engineering-design-experimental-methods": {
        "primary_zone": "training-center",
        "secondary_zones": ("bio-lab", "fabrication-yard"),
        "rationale": "Cross-disciplinary experimental design, DOE, metrology, uncertainty propagation, SPC, and reliability V&V anchored in training-center with direct support for bio-lab and fabrication-yard validation.",
    },
    "physical-chemistry": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("life-support", "fabrication-yard"),
        "rationale": "Physical chemistry supports thermodynamic, spectroscopic, and kinetic modeling for bio-lab assays, closed-loop life-support gas/solution equilibria, and fabrication-yard materials energetics.",
    },
    "developmental-biology": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("medical-research", "neonatal-support-research"),
        "rationale": "Developmental Biology anchors quantitative morphogen-gradient, somitogenesis, branching, and lineage-tracing literacy across bio-lab tissue-patterning models while supporting medical-research and neonatal-support-research framing.",
    },
    "microbiology": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("life-support", "farm"),
        "rationale": "Quantitative microbiology anchors sterile monitoring, chemostat kinetics, inactivation modeling, and microbial ecology across bio-lab containment, life-support water/bioreactor loops, and farm nitrogen cycling.",
    },
    "gene-therapy": {
        "primary_zone": "gene-editing-evidence",
        "secondary_zones": ("bio-lab", "medical-research"),
        "rationale": "Vector MOI/Poisson transduction, AAV/LV/LNP kinetics, off-target/indel quantification, and CMC potency comparability anchor gene-editing-evidence while supporting bio-lab analytical assays and non-clinical medical-research models.",
    },
    "bioethics": {
        "primary_zone": "training-center",
        "secondary_zones": ("gene-editing-evidence", "medical-research"),
        "rationale": "Bioethics anchors research integrity, informed consent, algorithmic fairness, genomic privacy, and DURC risk-benefit governance in training-center, informing gene-editing-evidence and non-clinical medical-research audits.",
    },
    "tissue-engineered-drug-discovery": {
        "primary_zone": "medical-research",
        "secondary_zones": ("bio-lab", "gene-editing-evidence"),
        "rationale": "MPS organ-chip assay qualification, permeability/sorption corrections, clearance modeling, and HTS QC directly support medical-research compound screening, bio-lab validation, and gene-editing-evidence.",
    },
    "biotherapeutic-manufacturing": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("life-support", "medical-research"),
        "rationale": "Upstream cellular culture, kLa mass transfer, and downstream bioseparations anchor in bio-lab while fluid/resource utilities and therapeutic purification analytics connect to life-support and medical-research.",
    },
    "cell-culture-stem-cell-lab": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("medical-research", "gene-editing-evidence"),
        "rationale": "Quantitative cell-culture and stem-cell laboratory QC concepts—aseptic airflow, Poisson counting, CO2 buffering, oxygen diffusion, STR/karyotype/mycoplasma Bayes QC, and lineage traceability—anchor bio-lab operations and assay rigor.",
    },
    "medicinal-chemistry": {
        "primary_zone": "medical-research",
        "secondary_zones": ("bio-lab",),
        "rationale": "Medicinal Chemistry centers on quantitative target-ligand binding thermodynamics, SAR/QSAR, covalent kinact/KI kinetics, prodrug activation, and multi-parameter optimization (medical-research), supported by synthetic in vitro assays (bio-lab).",
    },
    "pharmacology": {
        "primary_zone": "medical-research",
        "secondary_zones": ("bio-lab", "neonatal-support-research"),
        "rationale": "Quantitative receptor-ligand pharmacology, compartmental kinetics, and enzyme inhibition modeling support non-clinical assay interpretation in medical-research with secondary relevance to bio-lab and neonatal-support-research.",
    },
    "drug-discovery-translation": {
        "primary_zone": "medical-research",
        "secondary_zones": ("bio-lab", "training-center"),
        "rationale": "Drug Discovery and Translational Science connects medical-research target triage, binding kinetics, and QSP identifiability with bio-lab HTS/clearance validation and training-center statistical experimental design.",
    },
    "biomedical-engineering-design": {
        "primary_zone": "medical-research",
        "secondary_zones": ("bio-lab", "neonatal-support-research"),
        "rationale": "Biomedical Engineering Design bridges medical-research instrument architecture with bio-lab verification metrology and neonatal-support-research isolation, bioheat, and reliability bounds.",
    },
    "nuclear-thermal-hydraulics-materials": {
        "primary_zone": "life-support",
        "secondary_zones": ("fabrication-yard",),
        "rationale": "Thermal-hydraulic coolant loops, natural-circulation decay heat removal, and shielding/structural fuel materials directly support closed-loop facility thermal management (life-support) and structural material limits (fabrication-yard).",
    },
    "nuclear-systems-integration-capstone": {
        "primary_zone": "life-support",
        "secondary_zones": ("fabrication-yard", "training-center"),
        "rationale": "Synthetic eight-week integration audit links neutronics, thermal-hydraulic margins, decay-heat and fuel-cycle ledgers, fuel-pin conduction, shielding/detection screening and uncertainty budgets to closed-loop facility power and thermal management (life-support), structural material limits (fabrication-yard) and quantitative systems training (training-center).",
    },
    "statistical-quantum-physics": {
        "primary_zone": "training-center",
        "secondary_zones": ("bio-lab", "fabrication-yard"),
        "rationale": "Upper-division statistical mechanics and quantum physics anchors quantitative foundations in training-center while supporting spectroscopic/cryogenic diagnostics in bio-lab and quantum-semiconductor constraints in fabrication-yard.",
    },
    "structural-design-site-systems": {
        "primary_zone": "fabrication-yard",
        "secondary_zones": ("farm", "life-support"),
        "rationale": "Upper-division structural design, geotechnical foundations, earth retention, and site stormwater systems anchor heavy facility framing in the fabrication yard while interfacing with agricultural site grading/drainage and life-support envelopes.",
    },
    "optics-photonics-microscopy": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("training-center", "robotics-bay"),
        "rationale": "Ray/wave optics, Abbe/Rayleigh microscopy resolution, fluorescence filter-cube SNR budgets, and open-hardware microscope calibration directly support bio-lab optical phenotyping, training-center physics metrology, and robotics-bay machine-vision alignment.",
    },
    "microfluidics-lab-on-a-chip": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("medical-research", "robotics-bay"),
        "rationale": "Low-Reynolds Hagen-Poiseuille resistance networks, Peclet laminar mixing, droplet microfluidics, and PDMS organ-on-a-chip oxygen transport slash assay reagent volumes in bio-lab workflows while connecting to medical-research screening models and automated fluidics in robotics-bay.",
    },
    "computational-biology-bioinformatics": {
        "primary_zone": "medical-research",
        "secondary_zones": ("bio-lab", "gene-editing-evidence"),
        "rationale": "Dynamic-programming sequence alignment, Karlin-Altschul statistics, RNA-seq differential expression, Benjamini-Hochberg FDR control, metabolic FBA, Hill regulatory ODEs, and synthetic aging-clock leakage audits anchor medical-research computational analysis alongside bio-lab and gene-editing-evidence workflows.",
    },
    "machine-learning-autonomous-science": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("bio-lab", "training-center", "medical-research"),
        "rationale": "Regularized empirical risk minimization, gradient conditioning, probability calibration, microscopy segmentation metrics, Gaussian-process Bayesian optimization for DBTL assay loops, and distribution-shift audits anchor autonomous experimentation in robotics-bay while supporting bio-lab, training-center, and medical-research modeling.",
    },
    "electrochemistry-batteries-energy-storage": {
        "primary_zone": "life-support",
        "secondary_zones": ("fabrication-yard", "robotics-bay"),
        "rationale": "Nernst thermodynamics, Butler-Volmer polarization, Randles EIS diagnostics, SEI capacity-fade models, PEM electrolysis, and off-grid LFP/redox-flow storage sizing anchor resilient facility power autonomy in life-support while interfacing with fabrication-yard thermal hardware and robotics-bay battery packs.",
    },
    "precision-manufacturing-open-hardware-fabrication": {
        "primary_zone": "fabrication-yard",
        "secondary_zones": ("robotics-bay", "bio-lab"),
        "rationale": "Merchant cutting mechanics, Taylor tool-life scaling, additive-manufacturing anisotropy, kinematic couplings, Abbe/thermal error loops, GD&T RSS stacks, and open-hardware BOM amortization anchor self-fabricated lab equipment in fabrication-yard while reducing hardware costs across robotics-bay and bio-lab.",
    },
    "synthetic-biology-genetic-circuits": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("medical-research", "gene-editing-evidence"),
        "rationale": "Quantitative Hill transfer curves, toggle-switch bistability, feed-forward motifs, ribosomal-burden trade-offs, cell-free TX-TL kinetics, and conceptual biocontainment escape-rate modeling anchor benign computational bioengineering in bio-lab alongside medical-research and gene-editing-evidence workflows.",
    },
    "hvac-cleanrooms-environmental-control": {
        "primary_zone": "life-support",
        "secondary_zones": ("fabrication-yard", "bio-lab"),
        "rationale": "Building thermal envelopes, psychrometrics, ERV sensible heat recovery, cubic fan affinity laws, HEPA MPPS filtration, well-mixed ACH particle decay, and multi-zone differential pressure cascades anchor closed-loop environmental conditioning in life-support while interfacing with fabrication-yard enclosures and bio-lab clean spaces.",
    },
    "semiconductor-devices-photonics-microfabrication": {
        "primary_zone": "fabrication-yard",
        "secondary_zones": ("robotics-bay", "bio-lab"),
        "rationale": "PN junctions, photovoltaic fill-factor budgets, photodiode/CMOS imaging SNR, MOSFET electrostatics, Rayleigh lithography, silicon MEMS transducers, and defect-yield economics anchor open-hardware sensor and microdevice evaluation in fabrication-yard while supporting robotics-bay sensing and bio-lab optical instrumentation.",
    },
    "protein-engineering-structural-bioinformatics": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("medical-research", "gene-editing-evidence"),
        "rationale": "Benign computational protein folding thermodynamics, double-mutant epistasis, enzyme catalytic efficiency, SPR binding kinetics, directed-evolution library coverage, and docking enrichment audits anchor research-reagent and binder modeling in bio-lab alongside medical-research and gene-editing-evidence workflows.",
    },
    "computer-vision-perception-autonomous-robotics": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("bio-lab", "fabrication-yard"),
        "rationale": "Pinhole calibration, planar homography, stereo depth uncertainty, RANSAC/PnP pose estimation, image-based visual servoing, EKF/pose-graph SLAM, and C-space/RRT* motion planning anchor vision-guided low-cost lab automation in robotics-bay while supporting bio-lab plate handling and fabrication-yard metrology.",
    },
    "water-resources-closed-loop-environmental-engineering": {
        "primary_zone": "life-support",
        "secondary_zones": ("bio-lab", "farm"),
        "rationale": "Carbonate scaling indices, clarification, Carman-Kozeny filtration, reverse-osmosis osmotic pressure and fouling, EDI Type-I/II lab ultrapure water, UV-C Chick-Watson fluence, biological nutrient recovery, and rainwater/greywater storage reliability anchor closed-loop water utilities in life-support alongside bio-lab reagent water and farm reuse.",
    },
    "biomedical-imaging-medical-physics-diagnostics": {
        "primary_zone": "medical-research",
        "secondary_zones": ("bio-lab", "robotics-bay"),
        "rationale": "Synthetic X-ray/CT Hounsfield attenuation and FBP reconstruction, MRI Bloch/SPGR Ernst-angle contrast, ultrasound acoustic-impedance B-mode/Doppler models, PET coincidence correction, and MTF/DQE/Rose detectability audits anchor quantitative imaging physics in medical-research alongside bio-lab phantom metrology and robotics-bay open-hardware Halbach/ultrasound instrumentation.",
    },
    "power-electronics-motor-drives-actuation": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("life-support", "fabrication-yard"),
        "rationale": "Switched-mode converter volt-second/CCM-DCM design, inductor/transformer magnetics and Steinmetz core-loss budgets, MOSFET/SiC/GaN gate-drive and thermal SOA margins, averaged converter dynamics, and BLDC/PMSM Field-Oriented Control anchor electromechanical lab actuation in robotics-bay while supporting life-support DC power conditioning and fabrication-yard open-hardware drive hardware.",
    },
    "chemical-reaction-engineering-catalysis-separations": {
        "primary_zone": "life-support",
        "secondary_zones": ("bio-lab", "fabrication-yard"),
        "rationale": "Heterogeneous Langmuir-Hinshelwood catalytic kinetics, spherical Thiele/Weisz-Prater internal transport bounds, catalyst deactivation, Ergun packed-bed hydraulics, RTD dispersion, and Bohart-Adams adsorption/chromatography separations anchor closed-loop utility processing in life-support while supporting bio-lab reagent recovery and fabrication-yard benchtop catalyst/column hardware.",
    },
    "epigenetics-multiomics-aging-biomarkers": {
        "primary_zone": "medical-research",
        "secondary_zones": ("bio-lab", "gene-editing-evidence"),
        "rationale": "Quantitative nucleosome/chromatin kinetics, CpG methylation maintenance-drift ODEs, bulk cell-type deconvolution and Simpson-paradox clock confounding audits, Gompertz-Makeham/Cox survival calibration, and targeted amplicon QC assay economics anchor computational aging-biomarker modeling in medical-research alongside bio-lab sequencing QC and gene-editing-evidence workflows.",
    },
    "cryobiology-biopreservation-low-temperature-biophysics": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("medical-research", "life-support"),
        "rationale": "Synthetic Boyle-van 't Hoff osmotic equilibrium, Kedem-Katchalsky CPA transport, Mazur cooling kinetics, Gordon-Taylor vitrification, volumetric nanowarming, lyophilization, and LN2-vapor/Stirling cryostorage boil-off models anchor biopreservation metrology in bio-lab while supporting medical-research storage literacy and life-support cryogenic thermal budgets.",
    },
    "mass-spectrometry-proteomics-bioanalytical-instrumentation": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("medical-research", "fabrication-yard"),
        "rationale": "Ion mass-to-charge physics, ESI/MALDI ionization, quadrupole Mathieu stability, TOF/Orbitrap/FT-ICR resolution scaling, LC-MS/MS proteomics target-decoy FDR, isotope-dilution quantification, spectral flow unmixing, and foreline vacuum conductance models anchor quantitative bioanalytical instrumentation in bio-lab alongside medical-research assay interpretation and fabrication-yard open-hardware vacuum/optics BOMs.",
    },
    "optimal-control-state-estimation-robot-manipulation": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("drone-ops", "fabrication-yard"),
        "rationale": "Controllability/observability Gramians, Pontryagin/HJB optimality, continuous/discrete LQR, Kalman/EKF/UKF/particle state estimation, receding-horizon QP MPC, operational-space impedance/hybrid force control, friction-cone grasp mechanics, and open-hardware QDD manipulator BOM models anchor compliant manipulation in robotics-bay alongside drone-ops state estimation and fabrication-yard actuation hardware.",
    },
    "quantitative-neuroscience-neural-engineering": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("training-center",),
        "rationale": (
            "Synthetic cable biophysics, neural-interface noise budgets, glymphatic clearance, and "
            "brain-aging proteostasis models support bio-lab regenerative and longevity research literacy "
            "without making clinical, diagnostic, or human-implant claims."
        ),
    },
    "algorithms-data-structures-scientific-software": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("training-center", "bio-lab"),
        "rationale": (
            "Synthetic asymptotic analysis, spatial KD-tree/BVH geometry indexing, A*/flow scheduling, "
            "and cache-aware deterministic scientific pipelines support autonomous lab orchestration "
            "and robotics-bay compute planning without safety-critical software certification claims."
        ),
    },
    "rf-microwave-electromagnetics-antennas": {
        "primary_zone": "fabrication-yard",
        "secondary_zones": ("robotics-bay", "life-support"),
        "rationale": (
            "Synthetic transmission-line matching, VNA S-parameter de-embedding, cavity resonators, "
            "and EMI shielding budgets support open-hardware RF bench instrumentation, imaging coils, "
            "and communications troubleshooting without FCC/ITU or medical-SAR authorization claims."
        ),
    },
    "computational-mechanics-fem-cfd-multiphysics": {
        "primary_zone": "fabrication-yard",
        "secondary_zones": ("life-support", "robotics-bay"),
        "rationale": (
            "Synthetic Galerkin FEA, finite-volume CFD stability, Richardson/GCI mesh verification, "
            "and open-source multiphysics solver workflows reduce design-iteration hardware cost across "
            "structural, thermal, and fluid subsystems without PE stamping or ASME qualification claims."
        ),
    },
    "plasma-physics-fusion-vacuum-cryogenic-systems": {
        "primary_zone": "life-support",
        "secondary_zones": ("fabrication-yard", "training-center"),
        "rationale": "Synthetic Debye shielding, guiding-center drifts, ideal/resistive MHD equilibrium and stability, D-T Lawson power balance, Knudsen free-molecular UHV conductance/pump-down ODEs, and NbTi/Nb3Sn/REBCO superconducting magnet quench and MLI cryoplant budgets anchor advanced energy, vacuum, and cryogenic facility modeling in life-support alongside fabrication-yard UHV/PVD hardware and training-center plasma physics literacy.",
    },
    "systems-pharmacology-pkpd-drug-metabolism": {
        "primary_zone": "medical-research",
        "secondary_zones": ("bio-lab", "training-center"),
        "rationale": "Synthetic compartmental PK/PD, PBPK organ partitioning, CYP/UGT inhibition kinetics, Hill Emax/indirect-response hysteresis, and ADME/Tox exposure-margin dossiers anchor non-clinical computational pharmacology modeling in medical-research alongside bio-lab IVIVE assays and training-center ODE/sensitivity analysis.",
    },
    "flow-cytometry-single-cell-spatial-omics": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("medical-research", "gene-editing-evidence"),
        "rationale": "Synthetic laminar flow-cytometry optics, fluorescence spillover compensation and spectral unmixing, FACS droplet sorting, microfluidic Poisson single-cell loading, donor-level pseudobulk DE, and spatial multi-omics QC anchor cellular phenotyping metrology in bio-lab alongside medical-research aging cohorts and gene-editing-evidence workflows.",
    },
    "operating-systems-realtime-distributed-lab-computing": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("training-center", "fabrication-yard"),
        "rationale": "Synthetic kernel trap/VM/TLB budgets, lock-free SPSC ring buffers, RMS/EDF/IPCP real-time scheduling, DMA/ISR jitter decomposition, crash-consistent WAL telemetry, CAN-FD framing, PTP synchronization, and Raft/watchdog coordination anchor deterministic autonomous-lab controller literacy in robotics-bay alongside training-center systems computing and fabrication-yard instrumentation.",
    },
    "polymer-science-hydrogels-biofabrication-3d-printing": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("fabrication-yard", "medical-research"),
        "rationale": "Synthetic step- and chain-growth polymerization, Flory-Huggins mixing, Flory-Rehner hydrogel swelling and mesh diffusivity, linear viscoelasticity, Herschel-Bulkley bioink nozzle shear, Jacobs Beer-Lambert DLP working curves, and sacrificial-channel fidelity audits anchor open biofabrication modeling in bio-lab alongside fabrication-yard additive hardware and medical-research tissue constructs.",
    },
    "metallurgy-materials-processing": {
        "primary_zone": "fabrication-yard",
        "secondary_zones": ("life-support", "robotics-bay"),
        "rationale": "Synthetic crystal-structure, phase-diagram, diffusion, heat-treatment, solidification, welding, corrosion, fracture and creep models anchor alloy and process selection for fabrication-yard hardware while supporting life-support thermal/structural materials and robotics-bay actuator/machine hardware.",
    },
    "molecular-lab-practice": {
        "primary_zone": "bio-lab",
        "secondary_zones": ("medical-research", "gene-editing-evidence"),
        "rationale": "Synthetic nucleic-acid isolation, quantitation QC, electrophoresis, PCR/qPCR, sequencing-library, contamination-control, assay-validation and plate-automation audits anchor molecular bench practice and assay rigor in bio-lab alongside medical-research and gene-editing-evidence workflows.",
    },
    "molecular-oncology": {
        "primary_zone": "medical-research",
        "secondary_zones": ("bio-lab", "gene-editing-evidence"),
        "rationale": "Synthetic tumor growth kinetics, oncogene/tumor-suppressor two-hit logic, mutational signatures, tumor-microenvironment diffusion, immune-killing arithmetic, biomarker predictive values, ctDNA counts and variant interpretation anchor non-clinical computational oncology modeling in medical-research alongside bio-lab assays and gene-editing-evidence workflows.",
    },
    "pcb-design-fabrication": {
        "primary_zone": "robotics-bay",
        "secondary_zones": ("fabrication-yard", "bio-lab"),
        "rationale": "Synthetic controlled-impedance stackups, return-path discipline, power-integrity budgeting, DFM/land-pattern review, fabrication/assembly outputs, bring-up debugging and signal-integrity measurement anchor electronics hardware design in robotics-bay while supporting fabrication-yard release outputs and bio-lab instrumentation bring-up.",
    },
}


class SettlementContributionError(ValueError):
    """Raised when scenario, course manifest, or contribution checks fail."""


def canonical_json_bytes(obj: Any) -> bytes:
    """Return canonical UTF-8 LF JSON bytes with sorted keys and 2-space indent."""
    text = json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    return text.encode("utf-8")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise SettlementContributionError(f"duplicate JSON object key: {key!r}")
        result[key] = value
    return result


def _reject_constant(token: str) -> Any:
    raise SettlementContributionError(f"non-finite JSON constant not allowed: {token}")


def load_strict_json(path: Path) -> tuple[Any, bytes]:
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SettlementContributionError(f"{path}: invalid UTF-8: {exc}") from exc
    try:
        parsed = json.loads(
            text,
            object_pairs_hook=_reject_duplicate_keys,
            parse_constant=_reject_constant,
        )
    except json.JSONDecodeError as exc:
        raise SettlementContributionError(f"{path}: invalid JSON: {exc}") from exc
    return parsed, raw


def _decimal_to_float(value: Decimal) -> float:
    return float(round(value, 6))


def _format_decimal(value: Decimal) -> str:
    normalized = Decimal(f"{round(value, 6):.6f}").normalize()
    if normalized == Decimal(0):
        return "0"
    return format(normalized, "f")


def _check_safe_output_path(path: Path) -> None:
    if path.is_symlink():
        raise SettlementContributionError(f"refusing to write through symlink: {path}")
    for parent in path.parents:
        if parent.is_symlink():
            raise SettlementContributionError(f"refusing to write under symlink parent: {parent}")


def load_scenario(
    scenario_path: Path = DEFAULT_SCENARIO_PATH,
    *,
    verify_pin: bool = True,
) -> tuple[dict[str, Any], str]:
    """Load and validate the vendored settlement-001 scenario file."""
    obj, raw = load_strict_json(scenario_path)
    if not isinstance(obj, dict):
        raise SettlementContributionError("scenario root must be a JSON object")
    if obj.get("schema") != SCENARIO_SCHEMA:
        raise SettlementContributionError(
            f"scenario.schema must be {SCENARIO_SCHEMA!r}, got {obj.get('schema')!r}"
        )
    if obj.get("synthetic") is not True:
        raise SettlementContributionError("scenario.synthetic must be true")
    horizon = obj.get("horizon_days")
    if not isinstance(horizon, int) or isinstance(horizon, bool) or horizon <= 0:
        raise SettlementContributionError("scenario.horizon_days must be a positive integer")
    pop = obj.get("population")
    if (
        not isinstance(pop, dict)
        or not isinstance(pop.get("residents"), int)
        or isinstance(pop.get("residents"), bool)
        or pop["residents"] <= 0
    ):
        raise SettlementContributionError("scenario.population.residents must be a positive integer")

    scenario_sha = sha256_bytes(raw)
    if verify_pin:
        if obj.get("scenario_id") != EXPECTED_SCENARIO_ID:
            raise SettlementContributionError(
                f"scenario_id mismatch: expected {EXPECTED_SCENARIO_ID!r}, got {obj.get('scenario_id')!r}"
            )
        if scenario_sha != EXPECTED_SCENARIO_SHA256:
            raise SettlementContributionError(
                f"scenario SHA-256 mismatch: expected {EXPECTED_SCENARIO_SHA256}, got {scenario_sha}"
            )
    return obj, scenario_sha


def build_curriculum_zone_map(
    repo_root: Path = REPO_ROOT,
    scenario_path: Path = DEFAULT_SCENARIO_PATH,
    *,
    verify_pin: bool = True,
    hours_per_lesson: Decimal = SYNTHETIC_HOURS_PER_LESSON,
    cohort_passes: Decimal = COHORT_PASSES_PER_HORIZON,
) -> dict[str, Any]:
    """Read content/courses/*/course.json and compute per-zone synthetic training hours."""
    if hours_per_lesson <= 0:
        raise SettlementContributionError("hours_per_lesson must be positive")
    if cohort_passes <= 0:
        raise SettlementContributionError("cohort_passes must be positive")

    scenario, scenario_sha = load_scenario(scenario_path, verify_pin=verify_pin)
    horizon_days = int(scenario["horizon_days"])
    residents = int(scenario["population"]["residents"])
    horizon_dec = Decimal(horizon_days)
    residents_dec = Decimal(residents)

    zones_by_id = {z["zone_id"]: z for z in scenario["zones"]}
    courses_dir = repo_root / "content" / "courses"
    if not courses_dir.is_dir():
        raise SettlementContributionError(f"courses directory not found: {courses_dir}")

    manifest_paths = sorted(courses_dir.glob("*/course.json"))
    if not manifest_paths:
        raise SettlementContributionError(f"no course.json manifests found under {courses_dir}")

    discovered_ids = {p.parent.name for p in manifest_paths}
    mapped_ids = set(COURSE_ZONE_MAPPING.keys())
    unmapped = sorted(discovered_ids - mapped_ids)
    missing_from_disk = sorted(mapped_ids - discovered_ids)
    if unmapped:
        raise SettlementContributionError(
            "unmapped course(s) in content/courses/: " + ", ".join(unmapped)
        )
    if missing_from_disk:
        raise SettlementContributionError(
            "COURSE_ZONE_MAPPING references missing course(s): " + ", ".join(missing_from_disk)
        )

    course_records: list[dict[str, Any]] = []
    zone_acc: dict[str, dict[str, Any]] = {
        z["zone_id"]: {
            "zone_id": z["zone_id"],
            "zone_title": z["title"],
            "zone_repos": list(z["repos"]),
            "primary_course_ids": [],
            "secondary_course_ids": [],
            "primary_course_count": 0,
            "primary_lesson_count": 0,
            "primary_instructional_weeks": 0,
            "primary_lesson_question_refs": 0,
            "primary_lesson_card_refs": 0,
            "measured_workload_courses": 0,
            "unmeasured_workload_courses": 0,
            "_horizon_hours": Decimal(0),
        }
        for z in scenario["zones"]
    }

    total_lessons = 0
    total_weeks = 0
    total_lesson_q_refs = 0
    total_lesson_c_refs = 0
    total_assessments = 0
    measured_courses = 0
    unmeasured_courses = 0
    total_horizon_hours = Decimal(0)

    for manifest_path in manifest_paths:
        manifest, _ = load_strict_json(manifest_path)
        course_id = manifest["id"]
        if course_id != manifest_path.parent.name:
            raise SettlementContributionError(
                f"{manifest_path}: manifest id {course_id!r} != directory {manifest_path.parent.name!r}"
            )
        spec = COURSE_ZONE_MAPPING[course_id]
        primary_zone = spec["primary_zone"]
        secondary_zones = tuple(spec["secondary_zones"])
        if primary_zone not in zones_by_id:
            raise SettlementContributionError(
                f"{course_id}: unknown primary_zone {primary_zone!r}"
            )
        for sz in secondary_zones:
            if sz not in zones_by_id:
                raise SettlementContributionError(f"{course_id}: unknown secondary_zone {sz!r}")
            if sz == primary_zone:
                raise SettlementContributionError(
                    f"{course_id}: secondary_zone {sz!r} duplicates primary_zone"
                )

        modules = manifest.get("modules", [])
        lessons = [lesson for mod in modules for lesson in mod.get("lessons", [])]
        lesson_count = len(lessons)
        instructional_weeks = int(manifest["duration"]["instructional_weeks"] or 0)
        lesson_q_refs = sum(len(lesson.get("question_ids", [])) for lesson in lessons)
        lesson_c_refs = sum(len(lesson.get("card_ids", [])) for lesson in lessons)
        assessment_count = len(manifest.get("assessments", []))

        workload = manifest.get("workload", {})
        manifest_total_hours = workload.get("estimated_total_hours")
        workload_measured = (
            isinstance(manifest_total_hours, (int, float))
            and not isinstance(manifest_total_hours, bool)
            and math.isfinite(manifest_total_hours)
            and manifest_total_hours > 0
        )

        if workload_measured:
            horizon_hours = Decimal(str(manifest_total_hours)) * cohort_passes
            hours_status = "derived"
            measured_courses += 1
        else:
            horizon_hours = Decimal(lesson_count) * hours_per_lesson * cohort_passes
            hours_status = "declared_assumption"
            unmeasured_courses += 1

        daily_hours = horizon_hours / horizon_dec
        rel_source = f"content/courses/{course_id}/course.json"

        course_records.append(
            {
                "assessment_count": assessment_count,
                "course_id": course_id,
                "daily_training_hours": _decimal_to_float(daily_hours),
                "domain": manifest["domain"],
                "horizon_training_hours": _decimal_to_float(horizon_hours),
                "hours_status": hours_status,
                "instructional_weeks": instructional_weeks,
                "lesson_card_refs": lesson_c_refs,
                "lesson_count": lesson_count,
                "lesson_question_refs": lesson_q_refs,
                "level": manifest["level"],
                "manifest_total_hours": manifest_total_hours,
                "maturity": manifest["maturity"],
                "module_count": len(modules),
                "primary_zone": primary_zone,
                "rationale": spec["rationale"],
                "secondary_zones": list(secondary_zones),
                "source_ref": rel_source,
                "title": manifest["title"],
                "version": manifest["version"],
                "workload_basis": workload.get("basis", ""),
                "workload_measured": workload_measured,
            }
        )

        zrec = zone_acc[primary_zone]
        zrec["primary_course_ids"].append(course_id)
        zrec["primary_course_count"] += 1
        zrec["primary_lesson_count"] += lesson_count
        zrec["primary_instructional_weeks"] += instructional_weeks
        zrec["primary_lesson_question_refs"] += lesson_q_refs
        zrec["primary_lesson_card_refs"] += lesson_c_refs
        if workload_measured:
            zrec["measured_workload_courses"] += 1
        else:
            zrec["unmeasured_workload_courses"] += 1
        zrec["_horizon_hours"] += horizon_hours

        for sz in secondary_zones:
            zone_acc[sz]["secondary_course_ids"].append(course_id)

        total_lessons += lesson_count
        total_weeks += instructional_weeks
        total_lesson_q_refs += lesson_q_refs
        total_lesson_c_refs += lesson_c_refs
        total_assessments += assessment_count
        total_horizon_hours += horizon_hours

    zones_summary: list[dict[str, Any]] = []
    for z in scenario["zones"]:
        zrec = zone_acc[z["zone_id"]]
        zhours: Decimal = zrec.pop("_horizon_hours")
        zrec["primary_course_ids"].sort()
        zrec["secondary_course_ids"].sort()
        zrec["horizon_training_hours"] = _decimal_to_float(zhours)
        zrec["daily_training_hours"] = _decimal_to_float(zhours / horizon_dec)
        zones_summary.append(zrec)

    total_daily_hours = total_horizon_hours / horizon_dec
    daily_per_resident = total_daily_hours / residents_dec
    crew_hours_status = "derived" if unmeasured_courses == 0 else "declared_assumption"

    return {
        "assumptions": {
            "cohort_passes_per_horizon": _decimal_to_float(cohort_passes),
            "synthetic_hours_per_lesson": _decimal_to_float(hours_per_lesson),
            "workstation_kw_per_active_learner": _decimal_to_float(
                WORKSTATION_KW_PER_ACTIVE_LEARNER
            ),
        },
        "courses": course_records,
        "horizon_days": horizon_days,
        "residents": residents,
        "scenario_id": scenario["scenario_id"],
        "scenario_sha256": scenario_sha,
        "synthetic": True,
        "totals": {
            "all_zones_covered": all(z["primary_course_count"] >= 1 for z in zones_summary),
            "assessment_count": total_assessments,
            "course_count": len(course_records),
            "crew_hours_status": crew_hours_status,
            "daily_hours_per_resident": _decimal_to_float(daily_per_resident),
            "instructional_weeks": total_weeks,
            "lesson_card_refs": total_lesson_c_refs,
            "lesson_count": total_lessons,
            "lesson_question_refs": total_lesson_q_refs,
            "measured_workload_courses": measured_courses,
            "total_daily_crew_hours": _decimal_to_float(total_daily_hours),
            "total_horizon_training_hours": _decimal_to_float(total_horizon_hours),
            "unmeasured_workload_courses": unmeasured_courses,
        },
        "zones": zones_summary,
    }


def render_curriculum_markdown(mapping: dict[str, Any]) -> str:
    """Render a deterministic Markdown summary of per-zone curriculum coverage."""
    totals = mapping["totals"]
    assumptions = mapping["assumptions"]
    lines = [
        f"# Settlement Curriculum-Hours & Zone-Coverage Map — `{mapping['scenario_id']}`",
        "",
        f"- **Scenario SHA-256:** `{mapping['scenario_sha256']}`",
        f"- **Horizon:** {mapping['horizon_days']} synthetic days ({mapping['residents']} residents)",
        f"- **Authored partial courses mapped:** {totals['course_count']} "
        f"({totals['lesson_count']} lessons, {totals['instructional_weeks']} declared instructional weeks)",
        f"- **Manifest workload status:** {totals['measured_workload_courses']} measured, "
        f"{totals['unmeasured_workload_courses']} unmeasured (`workload.estimated_total_hours = null`)",
        f"- **Synthetic planning allowance (unmeasured courses):** "
        f"{_format_decimal(Decimal(str(assumptions['synthetic_hours_per_lesson'])))} h/lesson × "
        f"{_format_decimal(Decimal(str(assumptions['cohort_passes_per_horizon'])))} cohort pass / "
        f"{mapping['horizon_days']} days",
        f"- **Total synthetic training demand:** "
        f"{_format_decimal(Decimal(str(totals['total_horizon_training_hours'])))} crew-hours / "
        f"{mapping['horizon_days']} days = "
        f"**{_format_decimal(Decimal(str(totals['total_daily_crew_hours'])))} crew-hours/day** "
        f"({_format_decimal(Decimal(str(totals['daily_hours_per_resident'])))} h/resident/day, "
        f"status `{totals['crew_hours_status']}`)",
        "",
        "| Zone | Primary courses | Lessons | Horizon hours (30 d) | Daily crew-hours | Secondary cross-links |",
        "| --- | --- | ---: | ---: | ---: | --- |",
    ]
    for zone in mapping["zones"]:
        primary_str = ", ".join(f"`{cid}`" for cid in zone["primary_course_ids"])
        secondary_str = (
            ", ".join(f"`{cid}`" for cid in zone["secondary_course_ids"])
            if zone["secondary_course_ids"]
            else "_none_"
        )
        lines.append(
            f"| `{zone['zone_id']}` | {primary_str} | {zone['primary_lesson_count']} | "
            f"{_format_decimal(Decimal(str(zone['horizon_training_hours'])))} | "
            f"{_format_decimal(Decimal(str(zone['daily_training_hours'])))} | {secondary_str} |"
        )
    lines.append("")
    return "\n".join(lines)


def build_contribution(
    repo_root: Path = REPO_ROOT,
    scenario_path: Path = DEFAULT_SCENARIO_PATH,
    *,
    verify_pin: bool = True,
) -> dict[str, Any]:
    """Build and self-validate the settlement-contribution/1 JSON for training-center."""
    scenario, scenario_sha = load_scenario(scenario_path, verify_pin=verify_pin)
    mapping = build_curriculum_zone_map(
        repo_root=repo_root,
        scenario_path=scenario_path,
        verify_pin=verify_pin,
    )

    totals = mapping["totals"]
    horizon_days = int(mapping["horizon_days"])
    residents = int(mapping["residents"])
    course_count = int(totals["course_count"])
    lesson_count = int(totals["lesson_count"])
    measured_count = int(totals["measured_workload_courses"])
    unmeasured_count = int(totals["unmeasured_workload_courses"])

    # Exact Decimal arithmetic for crew_hours_per_day and workstation electricity_kwh_per_day
    total_horizon_hours = sum(
        (
            Decimal(str(c["manifest_total_hours"])) * COHORT_PASSES_PER_HORIZON
            if c["workload_measured"]
            else Decimal(c["lesson_count"]) * SYNTHETIC_HOURS_PER_LESSON * COHORT_PASSES_PER_HORIZON
        )
        for c in mapping["courses"]
    )
    crew_hours_per_day = total_horizon_hours / Decimal(horizon_days)
    hours_per_resident = crew_hours_per_day / Decimal(residents)
    workstation_kwh_per_day = crew_hours_per_day * WORKSTATION_KW_PER_ACTIVE_LEARNER
    crew_hours_status = "derived" if unmeasured_count == 0 else "declared_assumption"

    crew_basis = (
        f"Daily synthetic resident training demand across {course_count} partial courses "
        f"({lesson_count} authored lessons read directly from content/courses/*/course.json, "
        f"partitioned across all {len(mapping['zones'])} settlement-001 zones with zero double-counting). "
        f"Because {unmeasured_count}/{course_count} course manifests declare "
        f"workload.estimated_total_hours = null (unmeasured; {measured_count} measured), "
        f"a declared synthetic planning allowance of {_format_decimal(SYNTHETIC_HOURS_PER_LESSON)} h/lesson "
        f"for {_format_decimal(COHORT_PASSES_PER_HORIZON)} cohort pass across the {horizon_days}-day horizon "
        f"gives {_format_decimal(total_horizon_hours)} h / {horizon_days} d = "
        f"{_format_decimal(crew_hours_per_day)} crew-hours/day "
        f"({_format_decimal(hours_per_resident)} h/resident/day for {residents} residents). "
        f"Not measured workload, semester credit, or competency evidence."
    )

    elec_basis = (
        f"Declared synthetic training-center workstation and local CourseLab reader electrical load: "
        f"{_format_decimal(crew_hours_per_day)} crew-hours/day * "
        f"{_format_decimal(WORKSTATION_KW_PER_ACTIVE_LEARNER)} kW/active learner-hour "
        f"(150 W average workstation, display, and local reader server share) = "
        f"{_format_decimal(workstation_kwh_per_day)} kWh/day across the {horizon_days}-day horizon; "
        f"facility HVAC and ambient lighting are excluded and not imputed."
    )

    contribution: dict[str, Any] = {
        "schema": CONTRIBUTION_SCHEMA,
        "scenario_id": scenario["scenario_id"],
        "scenario_sha256": scenario_sha,
        "repo": REPO_ID,
        "zone_id": ZONE_ID,
        "site": scenario["default_site"],
        "synthetic": True,
        "resources": [
            {
                "resource": "electricity_kwh_per_day",
                "direction": "demand",
                "value": _decimal_to_float(workstation_kwh_per_day),
                "status": "declared_assumption",
                "basis": elec_basis,
                "source_ref": "tools/settlement_contribution.py; content/courses/*/course.json",
            },
            {
                "resource": "water_l_per_day",
                "direction": "demand",
                "value": None,
                "status": "not_assessed",
                "basis": (
                    "uniStemCourseSimulators models digital STEM courseware, local study calculators, "
                    "and virtual bench-practice simulations only; training-center facility water demand "
                    "is not modeled and not imputed."
                ),
                "source_ref": "README.md",
            },
            {
                "resource": "floor_area_m2",
                "direction": "demand",
                "value": None,
                "status": "not_assessed",
                "basis": (
                    "uniStemCourseSimulators is a courseware and simulation repository without physical "
                    "classroom or training-center architectural floor-area sizing; not imputed."
                ),
                "source_ref": "README.md",
            },
            {
                "resource": "crew_hours_per_day",
                "direction": "demand",
                "value": _decimal_to_float(crew_hours_per_day),
                "status": crew_hours_status,
                "basis": crew_basis,
                "source_ref": "content/courses/*/course.json; tools/settlement_contribution.py",
            },
            {
                "resource": "robot_hours_per_day",
                "direction": "demand",
                "value": None,
                "status": "not_assessed",
                "basis": (
                    "uniStemCourseSimulators authors educational robotics and mechatronics lessons only "
                    "and does not allocate physical humanoid robot operating hours; not imputed."
                ),
                "source_ref": "content/courses/robotics/course.json",
            },
            {
                "resource": "drone_flight_minutes_per_day",
                "direction": "demand",
                "value": None,
                "status": "not_assessed",
                "basis": (
                    "uniStemCourseSimulators does not schedule or model physical aerial drone flight "
                    "minutes; cross-ledger survey exercises use synthetic teaching worksheets only."
                ),
                "source_ref": "content/courses/agriculture-construction-habitats/course.json",
            },
            {
                "resource": "oxygen_kg_per_day",
                "direction": "demand",
                "value": None,
                "status": "not_assessed",
                "basis": (
                    "uniStemCourseSimulators does not model resident metabolic oxygen consumption; "
                    "habitat atmosphere ledgers are owned by life-support."
                ),
                "source_ref": "README.md",
            },
            {
                "resource": "consumables_kg_per_day",
                "direction": "demand",
                "value": None,
                "status": "not_assessed",
                "basis": (
                    "uniStemCourseSimulators delivers digital courseware and virtual bench simulations "
                    "only; physical laboratory or classroom consumables mass is not modeled and not imputed."
                ),
                "source_ref": "README.md",
            },
            {
                "resource": "food_kcal_per_day",
                "direction": "demand",
                "value": None,
                "status": "not_assessed",
                "basis": (
                    "uniStemCourseSimulators does not model resident caloric food consumption; "
                    "food supply and demand are modeled outside the training-center courseware repository."
                ),
                "source_ref": "README.md",
            },
        ],
        "services": [
            {
                "service_id": "crew_training",
                "direction": "provides",
                "counterpart_zone": None,
                "status": "derived",
                "description": (
                    f"Provides {course_count} partial, unreviewed, formative-only interactive STEM, "
                    f"habitat, agriculture, construction, bioengineering, and robotics courses "
                    f"({lesson_count} authored lessons mapped across all {len(mapping['zones'])} "
                    f"settlement-001 zones), local study calculators, and virtual bench-practice "
                    f"protocols. No academic credit, accreditation, university equivalency, course "
                    f"completion, or operational competency is claimed."
                ),
            },
            {
                "service_id": "power_and_water_utilities",
                "direction": "needs",
                "counterpart_zone": "life-support",
                "status": "declared_assumption",
                "description": (
                    f"Requires shared electrical bus supply ({_format_decimal(workstation_kwh_per_day)} "
                    f"kWh/day declared synthetic workstation and local reader assumption) from life-support."
                ),
            },
            {
                "service_id": "evidence_desk",
                "direction": "needs",
                "counterpart_zone": "medical-research",
                "status": "planned",
                "description": (
                    "Planned link-only evidence-desk provenance coordination for reproducible "
                    "cross-study citations and availability-status alignment in bioengineering and "
                    "regenerative-biology courses."
                ),
            },
        ],
        "dependencies": [
            {
                "on_repo": "habitat-resource-sandbox",
                "reason": (
                    "Canonical settlement-001 scenario contract, balance validator, and link-only "
                    "life-support utility context for closed-loop habitat courses."
                ),
            },
            {
                "on_repo": "rural-florida-agriculture",
                "reason": (
                    "Link-only agronomic and farm dispatch/recovery reference context for "
                    "agriculture-construction-habitats."
                ),
            },
            {
                "on_repo": "open-construction-equipment",
                "reason": (
                    "Link-only construction-gate (BG-001..015) and earthworks energy context for "
                    "agriculture-construction-habitats."
                ),
            },
            {
                "on_repo": "humanoid-robotics",
                "reason": (
                    "Link-only humanoid shared-workspace and robotics operations context for "
                    "robotics and agriculture-construction-habitats."
                ),
            },
            {
                "on_repo": "follow-me-drone-agent",
                "reason": "Link-only aerial inspection context for cross-ledger reconciliation lessons.",
            },
            {
                "on_repo": "aerial-workload-study",
                "reason": (
                    "Link-only aerial survey workload and coverage-gap review context for "
                    "cross-ledger reconciliation lessons."
                ),
            },
            {
                "on_repo": "base-editing-evidence",
                "reason": (
                    "Link-only plant base-editing evidence appraisal context for "
                    "agriculture-construction-habitats."
                ),
            },
            {
                "on_repo": "regen-workbench",
                "reason": (
                    "Planned evidence-desk provenance and availability-status alignment for "
                    "medical-research courses."
                ),
            },
        ],
        "gates": [
            "Owner review and approval of synthetic settlement-001 curriculum mapping and workstation energy assumptions pending.",
            (
                f"All {course_count} course packages remain partial, unreviewed, and formative-only; "
                "no academic credit, accreditation, university equivalency, course completion, or "
                "operational competency is claimed."
            ),
            (
                f"All {unmeasured_count} unmeasured course.json manifests declare "
                "workload.estimated_total_hours = null; synthetic crew_hours_per_day uses an explicitly "
                f"declared planning allowance ({_format_decimal(SYNTHETIC_HOURS_PER_LESSON)} h/lesson) "
                "rather than measured learner hours."
            ),
            "BG-001..015 remain UNRESOLVED (human authority required; no fabrication or construction authorization).",
            "Sustainability remains not_assessed across all modeled sites and courses.",
            (
                "No physical, habitation, life-support, clinical, biological, agronomic, or construction "
                "readiness claimed; AI-assisted synthetic hobby/learning prototype only."
            ),
        ],
        "generated_by": GENERATED_BY_CMD,
    }

    errors = validate_contribution_invariants(contribution, scenario, scenario_sha)
    if errors:
        raise SettlementContributionError(
            "built contribution failed invariant checks: " + "; ".join(errors)
        )
    return contribution


def validate_contribution_invariants(
    obj: dict[str, Any],
    scenario: dict[str, Any],
    expected_scenario_sha256: str,
) -> list[str]:
    """Verify settlement-contribution/1 invariants locally without importing external repos."""
    errors: list[str] = []
    required_top = {
        "schema",
        "scenario_id",
        "scenario_sha256",
        "repo",
        "zone_id",
        "site",
        "synthetic",
        "resources",
        "services",
        "dependencies",
        "gates",
        "generated_by",
    }
    if set(obj.keys()) != required_top:
        errors.append(f"top-level key mismatch: {sorted(obj.keys())}")
    if obj.get("schema") != CONTRIBUTION_SCHEMA:
        errors.append(f"schema must be {CONTRIBUTION_SCHEMA!r}")
    if obj.get("scenario_id") != scenario["scenario_id"]:
        errors.append("scenario_id mismatch")
    if obj.get("scenario_sha256") != expected_scenario_sha256:
        errors.append("scenario_sha256 mismatch")
    if obj.get("synthetic") is not True:
        errors.append("synthetic must be true")
    if obj.get("site") not in scenario["sites"]:
        errors.append("site not declared in scenario.sites")

    canonical_resources = list(scenario["resources"])
    seen_res: set[str] = set()
    seen_pairs: set[tuple[str, str]] = set()
    for idx, entry in enumerate(obj.get("resources", [])):
        res = entry.get("resource")
        direction = entry.get("direction")
        status = entry.get("status")
        value = entry.get("value")
        if res not in canonical_resources:
            errors.append(f"resources[{idx}].resource invalid: {res!r}")
        else:
            seen_res.add(res)
        if direction not in VALID_DIRECTIONS:
            errors.append(f"resources[{idx}].direction invalid: {direction!r}")
        pair = (str(res), str(direction))
        if pair in seen_pairs:
            errors.append(f"resources[{idx}] duplicate pair {pair}")
        seen_pairs.add(pair)
        if status not in VALID_RESOURCE_STATUSES:
            errors.append(f"resources[{idx}].status invalid: {status!r}")
        elif status == "not_assessed":
            if value is not None:
                errors.append(f"resources[{idx}].value must be null for not_assessed")
        else:
            if (
                not isinstance(value, (int, float))
                or isinstance(value, bool)
                or not math.isfinite(value)
                or value < 0
            ):
                errors.append(f"resources[{idx}].value must be finite non-negative number")

    missing_res = [r for r in canonical_resources if r not in seen_res]
    if missing_res:
        errors.append("missing canonical resources: " + ", ".join(missing_res))

    zone_ids = {z["zone_id"] for z in scenario["zones"]}
    service_ids = {s["service_id"] for s in scenario["services"]}
    for idx, svc in enumerate(obj.get("services", [])):
        if svc.get("service_id") not in service_ids:
            errors.append(f"services[{idx}].service_id invalid: {svc.get('service_id')!r}")
        if svc.get("direction") not in VALID_SERVICE_DIRECTIONS:
            errors.append(f"services[{idx}].direction invalid")
        if svc.get("status") not in VALID_SERVICE_STATUSES:
            errors.append(f"services[{idx}].status invalid")
        cz = svc.get("counterpart_zone")
        if cz is not None and cz not in zone_ids:
            errors.append(f"services[{idx}].counterpart_zone invalid: {cz!r}")

    gates = obj.get("gates", [])
    if len(set(gates)) != len(gates):
        errors.append("duplicate gates entries")

    return errors


def _cmd_emit(args: argparse.Namespace) -> int:
    scenario_path = Path(args.scenario)
    out_path = Path(args.out)
    try:
        contribution = build_contribution(
            repo_root=REPO_ROOT,
            scenario_path=scenario_path,
            verify_pin=not args.no_pin,
        )
        payload = canonical_json_bytes(contribution)
        if args.check:
            if not out_path.is_file():
                print(f"ERROR: missing contribution file: {out_path}", file=sys.stderr)
                return 2
            existing = out_path.read_bytes()
            if existing != payload:
                print(
                    f"DRIFT: {out_path} does not match freshly emitted canonical bytes "
                    f"(existing={sha256_bytes(existing)[:12]}, expected={sha256_bytes(payload)[:12]})",
                    file=sys.stderr,
                )
                return 2
            print(f"OK: {out_path} matches canonical output ({len(payload)} bytes, sha256={sha256_bytes(payload)})")
            return 0

        _check_safe_output_path(out_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(payload)
    except (OSError, SettlementContributionError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(f"Wrote {out_path} ({len(payload)} bytes, sha256={sha256_bytes(payload)})")
    return 0


def _cmd_map(args: argparse.Namespace) -> int:
    scenario_path = Path(args.scenario)
    try:
        mapping = build_curriculum_zone_map(
            repo_root=REPO_ROOT,
            scenario_path=scenario_path,
            verify_pin=not args.no_pin,
        )
    except (OSError, SettlementContributionError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    if args.format == "markdown":
        sys.stdout.write(render_curriculum_markdown(mapping))
    else:
        sys.stdout.write(canonical_json_bytes(mapping).decode("utf-8"))
    return 0


def _cmd_check(args: argparse.Namespace) -> int:
    scenario_path = Path(args.scenario)
    contrib_path = Path(args.contribution)
    verify_pin = not args.no_pin
    try:
        scenario, scenario_sha = load_scenario(scenario_path, verify_pin=verify_pin)
        if not contrib_path.is_file():
            print(f"ERROR: missing contribution file: {contrib_path}", file=sys.stderr)
            return 2

        # (a) Verify committed frozen Phase 2 snapshot is schema-valid and matches pinned SHA-256.
        frozen_obj, frozen_raw = load_strict_json(contrib_path)
        frozen_errors = validate_contribution_invariants(frozen_obj, scenario, scenario_sha)
        if frozen_errors:
            print(
                f"ERROR: frozen contribution failed schema validation: {'; '.join(frozen_errors)}",
                file=sys.stderr,
            )
            return 2
        frozen_sha = sha256_bytes(frozen_raw)
        if verify_pin and (
            frozen_sha != FROZEN_PHASE2_CONTRIBUTION_SHA256
            or len(frozen_raw) != FROZEN_PHASE2_CONTRIBUTION_BYTES
        ):
            print(
                f"ERROR: frozen contribution pin mismatch for {contrib_path} "
                f"(got {len(frozen_raw)} bytes / {frozen_sha}, expected "
                f"{FROZEN_PHASE2_CONTRIBUTION_BYTES} bytes / {FROZEN_PHASE2_CONTRIBUTION_SHA256})",
                file=sys.stderr,
            )
            return 2

        # (b) Verify live catalog emission is deterministic across two independent runs.
        live_map = build_curriculum_zone_map(
            repo_root=REPO_ROOT,
            scenario_path=scenario_path,
            verify_pin=verify_pin,
        )
        live_payload_1 = canonical_json_bytes(
            build_contribution(
                repo_root=REPO_ROOT,
                scenario_path=scenario_path,
                verify_pin=verify_pin,
            )
        )
        live_payload_2 = canonical_json_bytes(
            build_contribution(
                repo_root=REPO_ROOT,
                scenario_path=scenario_path,
                verify_pin=verify_pin,
            )
        )
        if live_payload_1 != live_payload_2:
            print("ERROR: live contribution emission is non-deterministic", file=sys.stderr)
            return 2
    except (OSError, SettlementContributionError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    live_lessons = int(live_map["totals"]["lesson_count"])
    delta_lessons = live_lessons - FROZEN_PHASE2_LESSON_COUNT
    delta_str = f"+{delta_lessons}" if delta_lessons >= 0 else str(delta_lessons)
    print(
        f"OK: frozen snapshot {contrib_path} valid ({len(frozen_raw)} bytes, sha256={frozen_sha}); "
        f"live catalog deterministic ({live_lessons} lessons, delta vs Phase 2 snapshot "
        f"{FROZEN_PHASE2_LESSON_COUNT}: {delta_str}, live_sha256={sha256_bytes(live_payload_1)})"
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Map uniStemCourseSimulators courses to settlement-001 zones and emit/verify "
            "examples/settlement-001/contribution.json."
        )
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_emit = sub.add_parser("emit", help="Emit canonical settlement-contribution/1 JSON.")
    p_emit.add_argument(
        "--scenario",
        default=str(DEFAULT_SCENARIO_PATH),
        help="Path to vendored settlement-scenario/1 JSON file.",
    )
    p_emit.add_argument(
        "--out",
        default=str(DEFAULT_CONTRIBUTION_PATH),
        help="Output path for settlement-contribution/1 JSON.",
    )
    p_emit.add_argument(
        "--check",
        action="store_true",
        help="Fail non-zero if --out does not match freshly emitted canonical bytes.",
    )
    p_emit.add_argument(
        "--no-pin",
        action="store_true",
        help="Skip pinned scenario SHA-256 verification (for synthetic test scenarios).",
    )
    p_emit.set_defaults(func=_cmd_emit)

    p_map = sub.add_parser("map", help="Print per-zone curriculum-hours and coverage report.")
    p_map.add_argument(
        "--scenario",
        default=str(DEFAULT_SCENARIO_PATH),
        help="Path to vendored settlement-scenario/1 JSON file.",
    )
    p_map.add_argument(
        "--format",
        choices=("json", "markdown"),
        default="markdown",
        help="Output format (default: markdown).",
    )
    p_map.add_argument(
        "--no-pin",
        action="store_true",
        help="Skip pinned scenario SHA-256 verification.",
    )
    p_map.set_defaults(func=_cmd_map)

    p_check = sub.add_parser(
        "check",
        help="Verify scenario pin, frozen snapshot pin/schema, and deterministic live emission.",
    )
    p_check.add_argument(
        "--scenario",
        default=str(DEFAULT_SCENARIO_PATH),
        help="Path to vendored settlement-scenario/1 JSON file.",
    )
    p_check.add_argument(
        "--contribution",
        default=str(DEFAULT_CONTRIBUTION_PATH),
        help="Path to committed contribution JSON file.",
    )
    p_check.add_argument(
        "--no-pin",
        action="store_true",
        help="Skip pinned scenario SHA-256 verification.",
    )
    p_check.set_defaults(func=_cmd_check)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
