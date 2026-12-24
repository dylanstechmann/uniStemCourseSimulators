# Goal-Driven Interdisciplinary & Focused Discipline Degree Tracks

`uniStemCourseSimulators` organizes all **86 authored partial course packages** (`0` remaining `catalog_only` planning nodes; backed by **63** deterministic Study Tools and **35** stateful Bench Practice simulations covering `86/86` packages) into **15 goal-driven degree tracks** — grouped into **4 Interdisciplinary Mission Tracks** and **11 Focused Discipline Degrees** — in [`content/curriculum-map.json`](../content/curriculum-map.json) and the catalog UI (`CourseCatalog.tsx`).

> **Self-Study & Open-Source Building Notice (Non-Credentialing):**  
> These tracks exist solely for **genuine self-study, quantitative engineering literacy, practical execution, and open-source hardware/software/lab building**. They are **not** university degrees, HR certificates, academic credit, transfer equivalency, or accredited engineering/medical qualifications. All authored packages remain `partial`, `unreviewed`, and `formative-only`, and clinical translation, human dosing, GMP/regulatory approval pathways, medical-device certification, PE structural stamps, commercial distribution, laser-operation authorization, radiological licensing, autonomous physical-actuator authorization, and physical facility/reactor operating authorization remain strictly out of scope.

---

## 1. Track Overview (15 Goal-Driven Tracks)

### 1.1 Four Interdisciplinary Mission Tracks

| Track ID | Title | Primary Capability Goal | Authored vs Queued Mix |
| :--- | :--- | :--- | :--- |
| `track-foundational-stem-engineering-core` | **Foundational STEM & Quantitative Engineering Core** | Build the calculus, linear algebra, differential equations, statistics, chemistry, physics, programming, cell biology, and measurement core needed across all advanced tracks. | 25 authored packages, 0 queued `catalog-only` nodes |
| `track-regenerative-medicine-bioengineering` | **Regenerative Medicine, Anti-Aging & Bioengineering** | Connect molecular/cellular biology, biophysics, biomaterials, bioreactors, microfluidics, quantitative microscopy, bioinformatics, nanomedicine, and geroscience to open-source scaffold fabrication, perfusion rigs, and phenotyping assays. | 34 authored packages, 0 queued `catalog-only` nodes |
| `track-autonomous-labs-robotics` | **Autonomous Labs, Instrumentation & Robotics** | Combine multivariable math, E&M, circuits, signals/control, programming, fabrication, biophysics, optical instrumentation, scientific machine learning, and robotics with embedded firmware and closed-loop assay automation. | 28 authored packages, 0 queued `catalog-only` nodes |
| `track-lab-facilities-energy-nuclear-materials` | **Lab Facilities, Construction, Energy, Materials & Nuclear Engineering** | Integrate chemistry, mechanics, materials, transport, chemical process design, construction systems, microgrid energy budgeting, and nuclear engineering for low-cost facility and energy design literacy. | 30 authored packages, 0 queued `catalog-only` nodes |

### 1.2 Eleven Focused Discipline Degrees

| Track ID | Title | Primary Capability Goal | Authored vs Queued Mix |
| :--- | :--- | :--- | :--- |
| `track-nuclear-engineering-radiation-systems` | **Nuclear Engineering & Radiation Systems** | Build quantitative literacy across neutron transport, reactor kinetics, thermal-hydraulics, irradiation materials, radiation spectroscopy, and synthetic nuclear-systems integration audits. | 22 authored packages, 0 queued `catalog-only` nodes |
| `track-electrical-computer-engineering` | **Electrical & Computer Engineering (ECE)** | Master circuits, analog/digital electronics, signals, feedback control, embedded computer architecture, sensor instrumentation, and facility power-systems modeling. | 22 authored packages, 0 queued `catalog-only` nodes |
| `track-mechanical-thermal-materials-engineering` | **Mechanical, Thermal-Fluids & Materials Engineering** | Unite statics, dynamics, mechanics of materials, thermodynamics, fluid mechanics, microfluidics, heat/mass transfer, materials fabrication, mechanical design, and feedback-controlled mechatronics. | 24 authored packages, 0 queued `catalog-only` nodes |
| `track-chemical-bioprocess-materials-engineering` | **Chemical, Bioprocess & Materials Engineering** | Connect chemistry, thermodynamics, transport phenomena, microfluidics, reaction engineering, process scale-up, bioreactor design, and polymer/biomaterials fabrication into quantitative mass-energy workflows. | 27 authored packages, 0 queued `catalog-only` nodes |
| `track-molecular-drug-discovery-pharmacology` | **Molecular Biology, Drug Discovery & Nanomedicine** | Bridge chemistry, cellular/molecular biology, immunology, biophysics, medicinal chemistry, pharmacology, computational biology, microfluidics, nanomedicine, gene therapy, and tissue-engineered assay design for preclinical evidence evaluation. | 30 authored packages, 0 queued `catalog-only` nodes |
| `track-civil-structural-closed-loop-habitats` | **Civil, Structural & Closed-Loop Habitat Engineering** | Combine statics, mechanics of materials, fluid mechanics, construction engineering, structural/site civil systems, thermal envelopes, microgrid energy, and closed-loop habitat resource accounting. | 22 authored packages, 0 queued `catalog-only` nodes |
| `track-biomedical-engineering` | **Biomedical Engineering (BME)** | Integrate quantitative physiology, transport, biomaterials, cellular biomechanics, bioreactors, microfluidics, fluorescence microscopy, nanomedicine, and biomedical instrumentation into open-hardware bioengineering design (MIT Course 20 comparator). | 26 authored packages, 0 queued `catalog-only` nodes |
| `track-computer-science-scientific-ai-labs` | **Computer Science, Scientific Computing & AI for Autonomous Labs** | Unite algorithmic programming, numerical computing, statistical machine learning, computational biology, embedded computer architecture, feedback control, and closed-loop active experimentation for open-source autonomous laboratories (MIT 6-3 / 6-7 comparator). | 24 authored packages, 0 queued `catalog-only` nodes |
| `track-physics-optics-applied-biophysics` | **Physics, Optics & Applied Biophysics** | Build rigorous physical-science fluency spanning classical mechanics, electromagnetism, statistical and quantum physics, Fourier optics and fluorescence microscopy, biophysics, continuum transport, and nuclear/radiation measurement physics (MIT Course 8 comparator). | 24 authored packages, 0 queued `catalog-only` nodes |
| `track-chemistry-analytical-materials-science` | **Chemistry & Analytical/Materials Science** | Connect general, organic, analytical, physical, and medicinal chemistry with biochemistry, materials science, nanomedicine, optical spectroscopy, and microfluidic reagent-minimizing assays (MIT Course 5 comparator). | 25 authored packages, 0 queued `catalog-only` nodes |
| `track-applied-mathematics-quantitative-modeling` | **Applied Mathematics, Statistics & Quantitative Modeling** | Develop deep mathematical and statistical modeling mastery across calculus, linear algebra, differential equations, numerical analysis, statistical inference, signal processing, feedback control, computational biology, and scientific machine learning (MIT Course 18C comparator). | 23 authored packages, 0 queued `catalog-only` nodes |

---

## 2. Interdisciplinary Mission Track Specifications

### 2.1 `track-foundational-stem-engineering-core` — Foundational STEM & Quantitative Engineering Core

- **Capability Goal:** Establish rigorous quantitative fluency across calculus, linear algebra, differential equations, statistics, general & organic chemistry, biochemistry, classical mechanics, electromagnetism, materials science, programming, cell biology, and bench metrology so learners can enter bioengineering, robotics, energy, or nuclear engineering tracks without hand-waving.
- **Non-Credentialing Framing:** Self-study preparation and open-source bench metrology foundation; provides no degree, HR certificate, transfer credit, or accredited prerequisite standing.
- **Staged Progression (25 Authored Packages):**
  - **Foundation:** `precalculus` (`0.2.0`), `calculus-1` (`0.8.0`), `calculus-2` (`0.8.0`), `linear-algebra` (`0.6.0`), `general-chemistry-1` (`0.8.0`), `physics-mechanics` (`0.8.0`), `programming` (`0.8.0`), `cell-biology` (`0.62.1`), `lab-measurement` (`0.2.0`).
  - **Core:** `calculus-3` (`0.8.0`), `differential-equations` (`0.8.0`), `statistics` (`0.10.0`), `general-chemistry-2` (`0.8.0`), `organic-chemistry` (`0.8.0`), `biochemistry` (`0.9.0`), `physics-em` (`0.9.0`), `materials-science` (`0.3.0`), `circuits-1` (`0.3.0`).
  - **Advanced:** `numerical-methods` (`0.3.0`), `organic-chemistry-2` (`0.2.0`), `statics` (`0.2.0`), `dynamics` (`0.3.0`), `thermodynamics` (`0.3.0`), `mechanics-of-materials` (`0.3.0`), `statistical-quantum-physics` (`0.3.0`).
- **Open-Source & Cost-Reducing Hands-On Projects:**
  1. **Low-Cost Metrology & Open-Source Bench Calibration:** Reproducible volumetric, gravimetric, and spectrophotometric verification protocols using off-the-shelf balances, open-source microcontrollers, and synthetic uncertainty ledgers instead of proprietary calibration contracts (`lab-measurement`, `programming`, `statistics`).
  2. **Open-Source Sensor & DAQ Bench Harness:** Low-cost signal-conditioning, voltage-divider, and calibration-curve acquisition harness built from commodity op-amps and microcontroller ADCs (`circuits`, `programming`).

---

### 2.2 `track-regenerative-medicine-bioengineering` — Regenerative Medicine, Anti-Aging & Bioengineering

- **Capability Goal:** Develop quantitative, mechanistic capability spanning cell/molecular biology, biophysics, scaffold fabrication, bioreactor oxygen transport, microfluidic organ-on-a-chip perfusion, quantitative fluorescence microscopy, bioinformatics, nanocarrier delivery, and aging biology—supporting open-source tissue-engineering hardware and reproducible assay workflows.
- **Non-Credentialing Framing:** Designed for independent scientific literacy and open-source bench tool prototyping; grants no clinical, medical, regulatory, HR certificate, or academic credit standing. Clinical translation, human dosing, FDA/EMA regulatory approval, and commercialization remain out of scope.
- **Staged Progression (34 Authored Packages):**
  - **Foundation:** `cell-biology` (`0.62.1`), `biochemistry` (`0.9.0`), `genetics` (`0.11.0`), `general-chemistry-2` (`0.8.0`), `organic-chemistry` (`0.8.0`), `statistics` (`0.10.0`), `lab-measurement` (`0.2.0`), `lab-biosafety` (`0.2.0`), `microbiology` (`0.2.0`).
  - **Core:** `physiology` (`0.9.0`), `biophysics` (`0.3.0`), `biomaterials` (`0.7.1`), `cellular-biomechanics` (`0.6.0`), `bioreactors` (`0.8.0`), `nanomedicine` (`0.3.0`), `cell-culture-practice` (`0.5.0`), `geroscience` (`0.13.0`).
  - **Advanced:** `molecular-biology` (`0.2.0`), `developmental-biology` (`0.2.0`), `immunology` (`0.2.0`), `stem-cell-biology` (`0.2.0`), `regenerative-medicine` (`0.2.0`), `gene-therapy` (`0.2.0`), `tissue-engineered-drug-discovery` (`0.2.0`), `biotherapeutic-manufacturing` (`0.2.0`), `cell-culture-stem-cell-lab` (`0.2.0`), `bioethics` (`0.2.0`), `medicinal-chemistry` (`0.2.0`), `pharmacology` (`0.3.0`), `drug-discovery-translation` (`0.2.0`), `biomedical-engineering-design` (`0.2.0`), `microfluidics-lab-on-a-chip` (`0.2.0`), `computational-biology-bioinformatics` (`0.2.0`), `optics-photonics-microscopy` (`0.2.0`).
- **Open-Source & Cost-Reducing Hands-On Projects:**
  1. **DIY Open-Source Bioprinter & Scaffold Fabrication:** Adapting commodity 3-axis motion stages, syringe pumps, and rheology-verified hydrogel formulations to fabricate porous scaffolds at a fraction of commercial bioprinter cost (`biomaterials`, `materials-engineering-fabrication`; link-only context: `owner-bioprinting-workbench`).
  2. **Open-Source Perfusion Bioreactor & Oxygen-Probe Rig:** Modular autoclavable perfusion chambers, peristaltic flow loops, and optical/electrochemical dissolved-oxygen monitoring using open BOMs (`bioreactors`, `transport`; link-only context: `owner-bioprinting-workbench`).
  3. **Low-Cost Cell-Phenotyping & Regenerative Assay Pipeline:** Standardized brightfield/hemocytometer counting, viability verification, and reproducible surrogate-endpoint auditing pipelines (`cell-culture-practice`, `geroscience`; link-only context: `owner-regen-workbench`).

---

### 2.3 `track-autonomous-labs-robotics` — Autonomous Labs, Instrumentation & Robotics

- **Capability Goal:** Train builders to design and verify sensor-rich mechatronic systems, embedded firmware, kinematic manipulators, quantitative optical instruments, active-learning Bayesian optimization loops, and closed-loop automated laboratory rigs capable of reproducible liquid handling and assay execution.
- **Non-Credentialing Framing:** Focused on self-study mastery and open-source laboratory automation builds; confers no engineering license, HR certificate, academic credit, or physical robot safety certification.
- **Staged Progression (28 Authored Packages):**
  - **Foundation:** `calculus-3` (`0.8.0`), `linear-algebra` (`0.6.0`), `differential-equations` (`0.8.0`), `physics-mechanics` (`0.8.0`), `physics-em` (`0.9.0`), `programming` (`0.8.0`), `statistics` (`0.10.0`), `lab-measurement` (`0.2.0`).
  - **Core:** `circuits` (`0.9.0`), `signals-control` (`0.7.0`), `robotics` (`0.9.1`), `materials-engineering-fabrication` (`0.4.0`), `biophysics` (`0.3.0`).
  - **Advanced:** `circuits-1` (`0.3.0`), `circuits-2` (`0.2.0`), `analog-electronics` (`0.3.0`), `digital-electronics` (`0.2.0`), `embedded-systems` (`0.2.0`), `computer-architecture-embedded-systems` (`0.2.0`), `signals-and-systems` (`0.3.0`), `feedback-control` (`0.3.0`), `instrumentation-and-sensors` (`0.2.0`), `mechanical-design` (`0.2.0`), `robotics-mechatronics` (`0.3.0`), `autonomous-labs-automation` (`0.2.0`), `engineering-design-experimental-methods` (`0.2.0`), `optics-photonics-microscopy` (`0.2.0`), `machine-learning-autonomous-science` (`0.2.0`).
- **Open-Source & Cost-Reducing Hands-On Projects:**
  1. **Open-Source Liquid-Handling & Closed-Loop Assay Automation:** Commodity stepper gantries, gravimetric feedback, and sensor-verified liquid transfer replacing expensive proprietary automated workstations (`autonomous-labs-automation`, `robotics`, `circuits`; link-only context: `owner-bioprinting-workbench`, `owner-regen-workbench`).
  2. **Modular Manipulator & CAD-to-Control Benchtop Hardware:** Parameterized CAD-to-simulation mechanisms, tolerance-checked fabrication parts, and bounded trajectory controllers (`robotics`, `materials-engineering-fabrication`; link-only context: `owner-machine-cad-agent`, `owner-humanoid-robotics`).

---

### 2.4 `track-lab-facilities-energy-nuclear-materials` — Lab Facilities, Construction, Energy, Materials & Nuclear Engineering

- **Capability Goal:** Equip learners to analyze and prototype modular laboratory structures, closed-loop utilities, local material testing, microgrid/storage energy budgets, chemical process recovery, and nuclear reactor/radiation-shielding physics.
- **Non-Credentialing Framing:** Built for independent technical literacy and open-source facility/energy modeling; provides no structural PE stamp, nuclear operating license, HR certificate, or academic credit.
- **Staged Progression (30 Authored Packages):**
  - **Foundation:** `calculus-1` (`0.8.0`), `calculus-2` (`0.8.0`), `calculus-3` (`0.8.0`), `differential-equations` (`0.8.0`), `general-chemistry-1` (`0.8.0`), `general-chemistry-2` (`0.8.0`), `physics-mechanics` (`0.8.0`), `physics-em` (`0.9.0`), `programming` (`0.8.0`).
  - **Core:** `statics-materials` (`0.10.0`), `materials-science` (`0.3.0`), `materials-engineering-fabrication` (`0.4.0`), `transport` (`0.8.0`), `chemical-engineering-foundations` (`0.4.0`), `chemical-process-design-scale-up` (`0.3.0`), `agriculture-construction-habitats` (`0.16.0`), `lab-biosafety` (`0.2.0`).
  - **Advanced:** `thermodynamics` (`0.3.0`), `fluid-mechanics` (`0.3.0`), `heat-mass-transfer` (`0.3.0`), `construction-engineering` (`0.2.0`), `nuclear-engineering` (`0.4.0`), `nuclear-thermal-hydraulics-materials` (`0.4.0`), `power-systems-lab-energy` (`0.3.0`), `analytical-chemistry` (`0.3.0`), `physical-chemistry` (`0.3.0`), `mechanics-of-materials` (`0.3.0`), `structural-design-site-systems` (`0.3.0`), `radiation-detection-measurement` (`0.4.0`), `nuclear-systems-integration-capstone` (`0.2.0`).
- **Open-Source & Cost-Reducing Hands-On Projects:**
  1. **Open-Source Modular Lab & Closed-Loop Habitat Build:** Containerized/modular lab framing, water-recovery accounting, and open-source construction tooling for lower-cost research workspaces (`agriculture-construction-habitats`, `construction-engineering`; link-only context: `owner-open-construction-equipment`, `owner-habitat-resource-sandbox`).
  2. **Microgrid Energy-Budget, Heat-Recovery & Thermal-Hydraulics Sizing:** Coupled solar/storage outage budgets, waste-heat recovery loops, and steady-state thermal-hydraulic sizing models (`transport`, `power-systems-lab-energy`, `nuclear-thermal-hydraulics-materials`, `chemical-process-design-scale-up`).
  3. **Local Materials Testing & Low-Cost Equipment Sourcing:** Open-hardware mechanical/corrosion test coupons, tolerance stack verification, and salvage/commodity sourcing audits (`materials-science`, `materials-engineering-fabrication`, `statics-materials`).
  4. **Synthetic Ex-Core Detector, Shield & Decay-Heat Integration Audit:** Synthetic/open-source integration audit chain linking source activity, gamma efficiency, shield transmission, decay-heat proxy, coolant/cladding margin, and parameter identifiability (`nuclear-engineering`, `nuclear-thermal-hydraulics-materials`, `radiation-detection-measurement`, `nuclear-systems-integration-capstone`; link-only context: `rdm-mit-ocw-22-09`, `rdm-nist-xcom`, `rdm-bnl-nudat3`).

---

## 3. Focused Discipline Degree Specifications

### 3.1 `track-nuclear-engineering-radiation-systems` — Nuclear Engineering & Radiation Systems

- **Capability Goal:** Build quantitative literacy across neutron transport, reactor kinetics, thermal-hydraulics, irradiation-resistant materials, radiation detection spectroscopy, and synthetic nuclear-systems integration audits.
- **Non-Credentialing & Non-Operational Framing:** Created strictly for independent self-study and open-source synthetic modeling; provides no nuclear operating license, radiological safety authorization, source-handling training, HR degree certificate, academic credit, or accreditation.
- **Staged Progression (22 Authored Packages):**
  - **Foundation:** `calculus-1`, `calculus-2`, `calculus-3`, `differential-equations`, `linear-algebra`, `general-chemistry-1`, `physics-mechanics`, `physics-em`, `programming`.
  - **Core:** `thermodynamics`, `fluid-mechanics`, `heat-mass-transfer`, `materials-science`, `statistical-quantum-physics`, `nuclear-engineering`.
  - **Advanced:** `nuclear-thermal-hydraulics-materials`, `radiation-detection-measurement`, `nuclear-systems-integration-capstone`, `power-systems-lab-energy`, `instrumentation-and-sensors`, `numerical-methods`, `lab-biosafety`.
- **Open-Source & Cost-Reducing Hands-On Projects (Synthetic/Educational Only):**
  1. **Synthetic Gamma Spectroscopy, Dead-Time & MDA Calibration Workbench:** Reproducible Python and spreadsheet calibration notebooks for peak-energy fitting, dead-time correction, Poisson counting statistics, and MDA using synthetic teaching spectra only — non-operational, non-radiological-licensing, and zero equipment/source purchase (`radiation-detection-measurement`, `instrumentation-and-sensors`, `numerical-methods`; link-only context: `rdm-mit-ocw-22-09`, `rdm-nist-xcom`, `rdm-bnl-nudat3`).
  2. **Open-Source Core Channel Thermal-Hydraulics & Cladding Margin Simulator:** Steady-state 1D axial heat-flux, coolant enthalpy rise, departure-from-nucleate-boiling proxy, and radial fuel-to-cladding conduction solvers with uncertainty propagation on synthetic benchmarks — strictly educational and non-operational (`nuclear-engineering`, `nuclear-thermal-hydraulics-materials`, `heat-mass-transfer`, `fluid-mechanics`; link-only context: `nuclear-thermal-hydraulics-materials-ref-mit-22-312`, `nuclear-thermal-hydraulics-materials-ref-doe-1012-v2`).
  3. **Synthetic Shield-Transmission, Decay-Heat & Parameter-Identifiability Bench:** Auditable systems-integration workbook coupling synthetic photon attenuation, buildup-factor sensitivity, Way-Wigner decay-heat proxies, and outage-power budgets with open NIST/BNL reference tables — excludes radiological licensing, source handling, or operational safety claims (`nuclear-systems-integration-capstone`, `nuclear-thermal-hydraulics-materials`, `radiation-detection-measurement`, `power-systems-lab-energy`; link-only context: `rdm-nist-xcom`, `rdm-bnl-nudat3`, `nuclear-thermal-hydraulics-materials-ref-mit-22-313j`).

---

### 3.2 `track-electrical-computer-engineering` — Electrical & Computer Engineering (ECE)

- **Capability Goal:** Master circuit theory, analog and digital electronics, signal processing, feedback control, embedded computer architecture, sensor instrumentation, and facility power-systems modeling for open-hardware systems.
- **Non-Credentialing Framing:** Designed exclusively for independent self-study and open-source hardware/firmware prototyping; grants no engineering license, electrical safety certification, HR degree certificate, academic credit, or accreditation.
- **Staged Progression (22 Authored Packages):**
  - **Foundation:** `calculus-1`, `calculus-2`, `calculus-3`, `linear-algebra`, `differential-equations`, `physics-mechanics`, `physics-em`, `programming`.
  - **Core:** `circuits-1`, `circuits-2`, `circuits`, `digital-electronics`, `signals-and-systems`, `analog-electronics`.
  - **Advanced:** `computer-architecture-embedded-systems`, `embedded-systems`, `feedback-control`, `signals-control`, `instrumentation-and-sensors`, `power-systems-lab-energy`, `robotics-mechatronics`, `numerical-methods`.
- **Open-Source & Cost-Reducing Hands-On Projects:**
  1. **Open-Source PCB & Analog Front-End (AFE) Sensor Conditioning Rig:** Low-noise differential amplifier, anti-aliasing filter, and ADC calibration stage using open KiCad/SPICE designs and commodity op-amps instead of turnkey lab signal-conditioning hardware (`circuits-1`, `circuits-2`, `analog-electronics`, `instrumentation-and-sensors`; link-only context: `nist-circuits-uncertainty`).
  2. **Deterministic Microcontroller & RTOS Closed-Loop Telemetry Node:** Interrupt-driven ADC sampling, fixed-rate digital filtering, PID feedback loops, and bounded serial/CAN logging on commodity ARM/RISC-V microcontrollers instead of proprietary PLC/DAQ controllers (`digital-electronics`, `computer-architecture-embedded-systems`, `embedded-systems`, `feedback-control`).
  3. **Low-Cost Bench Microgrid, Inverter & Protection Coordination Model:** Open SPICE/Python modeling of DC-bus regulation, PWM inverter filtering, fault-current thresholds, and battery-outage dispatch paired with low-voltage benchtop emulation — educational modeling only, not grid-interconnection certification (`power-systems-lab-energy`, `circuits`, `signals-control`, `numerical-methods`).

---

### 3.3 `track-mechanical-thermal-materials-engineering` — Mechanical, Thermal-Fluids & Materials Engineering

- **Capability Goal:** Unite statics, dynamics, mechanics of materials, thermodynamics, fluid mechanics, microfluidics, heat and mass transfer, materials fabrication, mechanical design, and feedback-controlled mechatronics for reproducible bench hardware.
- **Non-Credentialing Framing:** Built strictly for independent self-study and open-source mechanical prototyping; confers no PE stamp, pressure-vessel or structural sign-off, HR degree certificate, academic credit, or accreditation.
- **Staged Progression (24 Authored Packages):**
  - **Foundation:** `calculus-1`, `calculus-2`, `calculus-3`, `linear-algebra`, `differential-equations`, `general-chemistry-1`, `physics-mechanics`, `programming`.
  - **Core:** `statics`, `dynamics`, `mechanics-of-materials`, `statics-materials`, `thermodynamics`, `fluid-mechanics`, `heat-mass-transfer`, `materials-science`.
  - **Advanced:** `materials-engineering-fabrication`, `mechanical-design`, `feedback-control`, `robotics`, `robotics-mechatronics`, `engineering-design-experimental-methods`, `numerical-methods`, `microfluidics-lab-on-a-chip`.
- **Open-Source & Cost-Reducing Hands-On Projects:**
  1. **Open-Source Desktop Load-Frame & Strain-Gauge Coupon Rig:** Lead-screw compression/bending fixture built from commodity extrusions and HX711/load-cell/strain-gauge bridges to measure modulus and yield proxies on fabricated coupons instead of commercial universal testers (`statics`, `mechanics-of-materials`, `materials-science`, `engineering-design-experimental-methods`).
  2. **Modular Heat-Exchanger & Thermal-Fluid Flow-Loop Testbench:** Closed benchtop water loop using standard tubing, aquarium pumps, commodity thermistors, and turbine flow sensors to reconcile pressure drop, Nusselt correlations, and energy balances (`thermodynamics`, `fluid-mechanics`, `heat-mass-transfer`, `numerical-methods`).
  3. **CAD-to-Control Actuator Linkage & Tolerance-Stack Audit:** Open parametric CAD linkages, worst-case/RSS GD&T tolerance stacks for 3D-printed and CNC parts, and bounded PID tracking verification using off-the-shelf bearings and fasteners (`mechanical-design`, `materials-engineering-fabrication`, `dynamics`, `feedback-control`, `robotics-mechatronics`; link-only context: `owner-machine-cad-agent`, `owner-humanoid-robotics`).

---

### 3.4 `track-chemical-bioprocess-materials-engineering` — Chemical, Bioprocess & Materials Engineering

- **Capability Goal:** Connect stoichiometry, physical and analytical chemistry, thermodynamics, transport phenomena, microfluidics, reaction engineering, process scale-up, bioreactor design, and polymer/biomaterials fabrication into quantitative mass-energy workflows.
- **Non-Credentialing Framing:** Intended solely for independent self-study and open-source process/materials modeling; provides no chemical PE license, GMP or biosafety certification, HR degree certificate, academic credit, or accreditation.
- **Staged Progression (27 Authored Packages):**
  - **Foundation:** `calculus-1`, `calculus-2`, `calculus-3`, `differential-equations`, `general-chemistry-1`, `general-chemistry-2`, `organic-chemistry`, `physics-mechanics`, `programming`, `lab-measurement`.
  - **Core:** `organic-chemistry-2`, `analytical-chemistry`, `physical-chemistry`, `thermodynamics`, `transport`, `fluid-mechanics`, `heat-mass-transfer`, `chemical-engineering-foundations`, `materials-science`.
  - **Advanced:** `chemical-process-design-scale-up`, `bioreactors`, `biotherapeutic-manufacturing`, `biomaterials`, `materials-engineering-fabrication`, `lab-biosafety`, `statistics`, `microfluidics-lab-on-a-chip`.
- **Open-Source & Cost-Reducing Hands-On Projects:**
  1. **Modular Benchtop Reactor & Flowsheet Mass-Energy Balance Rig:** Open Python CSTR/PFR flowsheet solvers paired with low-hazard food-grade salt/dye tracer mixing tests to verify residence-time distributions, heat-duty sizing, and recycle closure without commercial simulator licenses (`chemical-engineering-foundations`, `chemical-process-design-scale-up`, `transport`, `heat-mass-transfer`).
  2. **Open-Source Bioreactor DO/kLa & Downstream Purification Modeling Skid:** Sparged-vessel oxygen-transfer (kLa), impeller shear, harvest clarification, and chromatography yield-purity models paired with open-BOM aqueous oxygenation checks — educational modeling only, no GMP or therapeutic instruction (`bioreactors`, `biotherapeutic-manufacturing`, `fluid-mechanics`, `lab-biosafety`; link-only context: `owner-bioprinting-workbench`).
  3. **Polymer & Hydrogel Scaffold Rheology and Degradation Audit Workflow:** Gravimetric swelling, filament-drop printability screening, and hydrolytic mass-loss curves using commodity alginate/gelatin stock and statistical experimental design ledgers (`biomaterials`, `materials-engineering-fabrication`, `analytical-chemistry`, `statistics`; link-only context: `owner-bioprinting-workbench`).

---

### 3.5 `track-molecular-drug-discovery-pharmacology` — Molecular Biology, Drug Discovery & Nanomedicine

- **Capability Goal:** Bridge chemistry, cellular and molecular biology, immunology, biophysics, medicinal chemistry, pharmacology, computational biology, microfluidics, nanomedicine, gene therapy, and tissue-engineered assay design for rigorous preclinical evidence evaluation.
- **Non-Credentialing & Non-Clinical Framing:** Developed solely for independent self-study and open-source non-clinical assay modeling; provides no medical, clinical, human-dosing, GMP, regulatory, HR degree certificate, academic credit, or accreditation standing.
- **Staged Progression (30 Authored Packages):**
  - **Foundation:** `general-chemistry-1`, `general-chemistry-2`, `organic-chemistry`, `cell-biology`, `biochemistry`, `genetics`, `statistics`, `lab-measurement`, `lab-biosafety`.
  - **Core:** `organic-chemistry-2`, `analytical-chemistry`, `molecular-biology`, `microbiology`, `physiology`, `immunology`, `biophysics`, `cell-culture-practice`.
  - **Advanced:** `medicinal-chemistry`, `pharmacology`, `nanomedicine`, `drug-discovery-translation`, `gene-therapy`, `tissue-engineered-drug-discovery`, `developmental-biology`, `stem-cell-biology`, `geroscience`, `bioethics`, `computational-biology-bioinformatics`, `microfluidics-lab-on-a-chip`, `cell-culture-stem-cell-lab`.
- **Open-Source & Cost-Reducing Hands-On Projects (Strictly Non-Clinical, Non-Dosing, Non-GMP):**
  1. **Open-Source UV-Vis & Plate-Reader Kinetics and Assay Audit Pipeline:** Deterministic Python curve-fitting for Michaelis-Menten kinetics, Hill IC50/EC50 curves, Z-prime metrics, and edge-effect diagnostics from open/synthetic absorbance CSVs instead of commercial curve-fitting suites (`analytical-chemistry`, `biochemistry`, `pharmacology`, `statistics`).
  2. **Synthetic In-Silico SAR, PK/PD & Nanocarrier Mass-Balance Workbench:** Open cheminformatics/ODE scripts integrating synthetic SAR filters, two-compartment PK exposure models, and nanocarrier encapsulation/release mass balances with attrition sensitivity checks (`medicinal-chemistry`, `pharmacology`, `nanomedicine`, `drug-discovery-translation`; link-only context: `owner-regen-workbench`).
  3. **Reproducible Cell-Identity, Vector-Titer & Assay QC Ledger:** Open-format CSV/JSON audit ledger for synthetic cell-line authentication checks, sterility gate records, vector copy-number normalization, and bioethical provenance checklists replacing proprietary LIMS/ELN tooling (`molecular-biology`, `gene-therapy`, `tissue-engineered-drug-discovery`, `bioethics`, `lab-biosafety`; link-only context: `nist-human-cell-line-authentication`, `owner-base-editing-evidence`).

---

### 3.6 `track-civil-structural-closed-loop-habitats` — Civil, Structural & Closed-Loop Habitat Engineering

- **Capability Goal:** Combine statics, mechanics of materials, fluid mechanics, construction engineering, structural and site civil systems, thermal envelopes, microgrid energy, and closed-loop habitat resource accounting for resilient low-cost facilities.
- **Non-Credentialing & No-Code-Release Framing:** Provided solely for independent self-study and open-source structural/habitat modeling; grants no PE stamp, structural code release, building permit authorization, HR degree certificate, academic credit, or accreditation.
- **Staged Progression (22 Authored Packages):**
  - **Foundation:** `precalculus`, `calculus-1`, `calculus-2`, `calculus-3`, `differential-equations`, `general-chemistry-1`, `physics-mechanics`, `programming`, `statistics`.
  - **Core:** `statics`, `mechanics-of-materials`, `statics-materials`, `fluid-mechanics`, `materials-science`, `construction-engineering`, `agriculture-construction-habitats`.
  - **Advanced:** `structural-design-site-systems`, `materials-engineering-fabrication`, `heat-mass-transfer`, `power-systems-lab-energy`, `engineering-design-experimental-methods`, `lab-biosafety`.
- **Open-Source & Cost-Reducing Hands-On Projects (No PE Stamp or Structural Code Release):**
  1. **Modular Open-Frame Lab Structure & Truss/Beam Deflection Coupon Rig:** Scale-model lumber/strut-channel truss and beam deflection rigs paired with open Python matrix-stiffness solvers and dial indicators to verify load paths and joint tolerances (`statics`, `mechanics-of-materials`, `construction-engineering`, `structural-design-site-systems`; link-only context: `owner-open-construction-equipment`).
  2. **Closed-Loop Water, Thermal-Envelope & Microgrid Outage Accounting Ledger:** Coupled rainwater/greywater recovery mass balances, building envelope heat-loss budgets, and multi-day solar-battery outage sizing ledgers to avoid overspending on oversized utility hardware (`agriculture-construction-habitats`, `heat-mass-transfer`, `power-systems-lab-energy`, `fluid-mechanics`; link-only context: `owner-habitat-resource-sandbox`).
  3. **Site Drainage, Bearing-Capacity & Concrete Mix QA Audit Model:** Open audit notebooks implementing rational-method runoff sizing, shallow-foundation bearing/settlement checks, and water-cement-ratio slump/cure strength QA checklists on synthetic and educational coupon data (`structural-design-site-systems`, `construction-engineering`, `materials-science`, `engineering-design-experimental-methods`; link-only context: `owner-open-construction-equipment`).

---

### 3.7 `track-biomedical-engineering` — Biomedical Engineering (BME)

- **Capability Goal:** Integrate quantitative physiology, transport, biomaterials, cellular biomechanics, bioreactors, microfluidics, fluorescence microscopy, nanomedicine, and biomedical instrumentation into open-hardware bioengineering design (MIT Course 20 comparator).
- **Non-Credentialing & Non-Clinical Framing:** Designed strictly for independent self-study and open-source bioengineering prototyping; provides no clinical standing, GMP qualification, medical-device certification, HR degree certificate, academic credit, or accreditation.
- **Staged Progression (26 Authored Packages):**
  - **Foundation:** `calculus-3`, `differential-equations`, `linear-algebra`, `statistics`, `physics-mechanics`, `physics-em`, `cell-biology`, `organic-chemistry`.
  - **Core:** `biochemistry`, `materials-science`, `circuits-1`, `fluid-mechanics`, `transport`, `physiology`, `signals-control`, `biophysics`.
  - **Advanced:** `cellular-biomechanics`, `biomaterials`, `bioreactors`, `microfluidics-lab-on-a-chip`, `optics-photonics-microscopy`, `nanomedicine`, `instrumentation-and-sensors`, `biomedical-engineering-design`, `regenerative-medicine`, `tissue-engineered-drug-discovery`.
- **Open-Source & Cost-Reducing Hands-On Projects (Strictly Non-Clinical, Non-GMP, Non-Medical-Device-Certification):**
  1. **Open-Source Microfluidic Organ-on-a-Chip & Hydraulic Compliance Bench:** Low-Reynolds-number microchannel perfusion rig linking Hagen-Poiseuille resistance, wall shear stress, oxygen transport, and hydraulic RC startup transients with uncertainty budgets using desktop resin/CNC molds and gravimetric flow checks instead of commercial microfluidic controllers (`microfluidics-lab-on-a-chip`, `fluid-mechanics`, `transport`, `bioreactors`; link-only context: `mloc-mit-6-777j`, `mloc-nist-fluid`, `owner-bioprinting-workbench`).
  2. **Open-Hardware Quantitative Fluorescence Microscope & PSF Calibration Rig:** Commodity infinity-corrected objective, LED excitation filter cube, and CMOS detector train benchmarking lateral bead PSF resolution, two-channel bleed-through unmixing, and shot/read-noise SNR budgets on synthetic and educational targets (`optics-photonics-microscopy`, `instrumentation-and-sensors`, `biophysics`, `biomedical-engineering-design`; link-only context: `opm-openflexure`, `opm-mit-20-309`, `opm-waters-microscopy`).
  3. **Biomaterial Scaffold Mechanobiology & Tissue-Model Assay Audit:** Hydrogel stiffness/swelling characterization, cellular biomechanics traction proxies, and synthetic tissue-model dose-response screening compiled into a reproducible design-transfer audit notebook (`biomaterials`, `cellular-biomechanics`, `regenerative-medicine`, `tissue-engineered-drug-discovery`; link-only context: `tissue-engineered-drug-discovery-ref-mit-20-441j-syllabus`, `owner-bioprinting-workbench`, `owner-regen-workbench`).

---

### 3.8 `track-computer-science-scientific-ai-labs` — Computer Science, Scientific Computing & AI for Autonomous Labs

- **Capability Goal:** Unite algorithmic programming, numerical computing, statistical machine learning, computational biology, embedded computer architecture, feedback control, and closed-loop active experimentation for open-source autonomous laboratories (MIT 6-3 / 6-7 comparator).
- **Non-Credentialing & Non-Operational Framing:** Created solely for independent self-study and synthetic or educational software prototyping; grants no autonomous physical-actuator authorization, clinical decision support standing, engineering license, HR degree certificate, academic credit, or accreditation.
- **Staged Progression (24 Authored Packages):**
  - **Foundation:** `calculus-1`, `calculus-2`, `calculus-3`, `linear-algebra`, `differential-equations`, `statistics`, `programming`, `lab-measurement`.
  - **Core:** `numerical-methods`, `physics-em`, `circuits-1`, `circuits-2`, `digital-electronics`, `signals-and-systems`, `instrumentation-and-sensors`, `engineering-design-experimental-methods`.
  - **Advanced:** `embedded-systems`, `computer-architecture-embedded-systems`, `feedback-control`, `robotics`, `robotics-mechatronics`, `autonomous-labs-automation`, `computational-biology-bioinformatics`, `machine-learning-autonomous-science`.
- **Open-Source & Cost-Reducing Hands-On Projects (Strictly Synthetic/Educational; No Physical-Actuator Authorization or Clinical Decision Support):**
  1. **Synthetic DBTL Surrogate Calibration & Bayesian Optimization Workbench:** Reproducible Gaussian process regression, Brier/ECE calibration diagnostics, Expected Improvement and UCB batch acquisition loops, and stopping-budget audits running locally on open Python libraries and synthetic assay tables (`machine-learning-autonomous-science`, `programming`, `statistics`, `numerical-methods`; link-only context: `mlas-mit-6-036`, `mlas-scikit-docs`, `mlas-nist-ai-rmf`).
  2. **Open-Source Sequence Alignment, RNA-Seq FDR & Flux-Balance Pipeline:** Deterministic Python modules for affine-gap dynamic programming, HMM decoding, Benjamini-Hochberg FDR control, stoichiometric FBA, and cross-validation leakage audits replacing commercial bioinformatics suites (`computational-biology-bioinformatics`, `programming`, `statistics`, `linear-algebra`; link-only context: `cbb-mit-7-91j`, `cbb-mit-6-047`, `cbb-ncbi-handbook`).
  3. **Deterministic Embedded Lab Controller & Closed-Loop Simulation Twin:** Fixed-rate microcontroller firmware, sensor-conditioning telemetry, digital filtering, and kinematic trajectory verification inside an open C/Python software-in-the-loop simulation harness (`autonomous-labs-automation`, `embedded-systems`, `computer-architecture-embedded-systems`, `feedback-control`, `robotics-mechatronics`; link-only context: `autolab-nist-handbook-pmc`, `owner-machine-cad-agent`, `owner-humanoid-robotics`).

---

### 3.9 `track-physics-optics-applied-biophysics` — Physics, Optics & Applied Biophysics

- **Capability Goal:** Build rigorous physical-science fluency spanning classical mechanics, electromagnetism, statistical and quantum physics, Fourier optics and fluorescence microscopy, biophysics, continuum transport, and nuclear/radiation measurement physics (MIT Course 8 comparator).
- **Non-Credentialing & Non-Operational Framing:** Provided solely for independent self-study and educational physical modeling; grants no laser-operation authorization, radiological licensing, radiation-safety certification, HR degree certificate, academic credit, or accreditation.
- **Staged Progression (24 Authored Packages):**
  - **Foundation:** `calculus-1`, `calculus-2`, `calculus-3`, `linear-algebra`, `differential-equations`, `programming`, `statistics`, `physics-mechanics`, `physics-em`.
  - **Core:** `general-chemistry-1`, `general-chemistry-2`, `lab-measurement`, `numerical-methods`, `thermodynamics`, `fluid-mechanics`, `materials-science`, `signals-and-systems`.
  - **Advanced:** `statistical-quantum-physics`, `optics-photonics-microscopy`, `biophysics`, `heat-mass-transfer`, `transport`, `nuclear-engineering`, `radiation-detection-measurement`.
- **Open-Source & Cost-Reducing Hands-On Projects (No Laser-Operation Authorization or Radiological Licensing):**
  1. **Open-Bench Diffraction Grating Spectrograph & PSF Resolution Audit:** Transmission-grating spectrograph and paraxial imaging train quantifying Abbe/Rayleigh resolution limits, MTF contrast transfer, wavelength calibration, and detector SNR budgets on synthetic and low-power LED setups (`optics-photonics-microscopy`, `physics-em`, `signals-and-systems`, `lab-measurement`; link-only context: `opm-mit-2-71`, `opm-openflexure`, `opm-openstax-uphy3`).
  2. **Computational Biophysics, Optical-Trap Stiffness & Membrane Transport Bench:** Open Python numerical solvers for Brownian harmonic trap power spectra, Stokes-Faxén drag corrections, statistical-mechanical partition functions, and continuum membrane/heat transport on synthetic teaching traces (`biophysics`, `statistical-quantum-physics`, `transport`, `numerical-methods`; link-only context: `statistical-quantum-physics-ref-mit-8-044-spring-2013`, `statistical-quantum-physics-ref-nist-codata`).
  3. **Synthetic Photon Attenuation, Counting Statistics & Detector Dead-Time Lab:** Synthetic gamma-ray attenuation coefficients, Poisson counting statistics, dead-time models, and MDA bounds reconciled against open NIST XCOM and BNL NuDat3 tables at zero hardware or source cost (`radiation-detection-measurement`, `nuclear-engineering`, `statistics`, `programming`; link-only context: `rdm-mit-ocw-22-09`, `rdm-nist-xcom`, `rdm-bnl-nudat3`).

---

### 3.10 `track-chemistry-analytical-materials-science` — Chemistry & Analytical/Materials Science

- **Capability Goal:** Connect general, organic, analytical, physical, and medicinal chemistry with biochemistry, materials science, nanomedicine, optical spectroscopy, and microfluidic reagent-minimizing assays for rigorous quantitative chemical literacy (MIT Course 5 comparator).
- **Non-Credentialing & Non-Clinical Framing:** Built strictly for independent self-study and open-source educational chemical modeling; provides no clinical standing, GMP qualification, regulatory approval, chemical-safety certification, HR degree certificate, academic credit, or accreditation.
- **Staged Progression (25 Authored Packages):**
  - **Foundation:** `calculus-1`, `calculus-2`, `calculus-3`, `differential-equations`, `statistics`, `programming`, `general-chemistry-1`, `general-chemistry-2`, `physics-mechanics`, `physics-em`.
  - **Core:** `organic-chemistry`, `organic-chemistry-2`, `analytical-chemistry`, `physical-chemistry`, `biochemistry`, `materials-science`, `lab-measurement`, `lab-biosafety`.
  - **Advanced:** `thermodynamics`, `fluid-mechanics`, `transport`, `medicinal-chemistry`, `nanomedicine`, `optics-photonics-microscopy`, `microfluidics-lab-on-a-chip`.
- **Open-Source & Cost-Reducing Hands-On Projects (Strictly Non-Clinical and Non-GMP):**
  1. **Open-Source Spectrophotometry, Titration & Metrology Uncertainty Bench:** Commodity LED-photodiode colorimeters or grating spectrographs paired with open Python Beer-Lambert calibration, acid-base speciation solvers, and NIST-style combined standard uncertainty budgets on low-hazard analytes (`analytical-chemistry`, `optics-photonics-microscopy`, `lab-measurement`, `statistics`; link-only context: `anachem-nist-tn1297-uncertainty`, `anachem-mit-ocw-5-310-fall-2019-syllabus`, `opm-mit-2-71`).
  2. **Microliter-Scale Lab-on-a-Chip Gradient & Reagent Cost-Reduction Audit:** Passive laminar serial-dilution microchannels, PDMS small-molecule sorption versus thermoplastic trade-offs, and active-versus-dead-volume reagent cost savings relative to 96-well plates on synthetic and low-hazard dye benchmarks (`microfluidics-lab-on-a-chip`, `physical-chemistry`, `transport`, `fluid-mechanics`; link-only context: `mloc-mit-10-302`, `mloc-nist-fluid`).
  3. **Synthetic Reaction Thermodynamics, SAR & Nanocarrier Formulation Audit:** Open Python chemical equilibrium/kinetics ODE solvers, synthetic structure-property screens, and nanocarrier encapsulation mass balances backed by NIST thermophysical reference tables (`organic-chemistry-2`, `physical-chemistry`, `medicinal-chemistry`, `materials-science`, `nanomedicine`; link-only context: `thermo-nist-webbook-fluid`, `mit-5-12-organic-chemistry-2005`, `owner-regen-workbench`).

---

### 3.11 `track-applied-mathematics-quantitative-modeling` — Applied Mathematics, Statistics & Quantitative Modeling

- **Capability Goal:** Develop deep mathematical and statistical modeling mastery across calculus, linear algebra, differential equations, numerical analysis, statistical inference, signal processing, feedback control, computational biology, and scientific machine learning (MIT Course 18C comparator).
- **Non-Credentialing Framing:** Designed solely for independent self-study and synthetic or educational quantitative benchmarking; provides no HR degree certificate, academic credit, transfer equivalency, statistical certification, or accreditation.
- **Staged Progression (23 Authored Packages):**
  - **Foundation:** `precalculus`, `calculus-1`, `calculus-2`, `calculus-3`, `linear-algebra`, `differential-equations`, `statistics`, `programming`, `physics-mechanics`.
  - **Core:** `numerical-methods`, `physics-em`, `general-chemistry-1`, `general-chemistry-2`, `cell-biology`, `genetics`, `engineering-design-experimental-methods`.
  - **Advanced:** `signals-and-systems`, `signals-control`, `feedback-control`, `transport`, `biophysics`, `computational-biology-bioinformatics`, `machine-learning-autonomous-science`.
- **Open-Source & Cost-Reducing Hands-On Projects (Strictly Synthetic/Educational Benchmarks):**
  1. **Reproducible Numerical Linear Algebra, ODE/PDE & Error-Convergence Suite:** Open Python/NumPy SVD/QR least-squares solvers, stiff ODE Runge-Kutta/implicit integrators, and finite-difference advection-diffusion transport benchmarks with Richardson extrapolation and condition-number diagnostics (`numerical-methods`, `linear-algebra`, `differential-equations`, `transport`, `programming`; link-only context: `mit-2086-numerical-computation-syllabus`, `mlas-mit-18-065`).
  2. **Synthetic Statistical Inference, Experimental Design & ML Calibration Benchmark:** End-to-end synthetic benchmark testing factorial DOE power, Benjamini-Hochberg FDR control, ridge/LASSO bias-variance trade-offs, nested CV leakage traps, and out-of-distribution calibration drift (`statistics`, `machine-learning-autonomous-science`, `computational-biology-bioinformatics`, `engineering-design-experimental-methods`; link-only context: `mlas-mit-18-065`, `mlas-scikit-docs`, `nist-sematech-process-monitoring-control`).
  3. **Coupled Dynamical Systems, Control Stability & Parameter-Identifiability Audit:** Open Python symbolic/numerical analysis of transfer-function poles, Nyquist/Bode stability margins, nonlinear Hill/biophysical equilibria, and log-sensitivity Jacobian rank deficiency to design orthogonal discrimination probes (`signals-and-systems`, `feedback-control`, `biophysics`, `calculus-3`; link-only context: `signals-and-systems-ref-mit-6003-syllabus`, `mlas-nist-ai-rmf`).

---

## 4. Authored Disciplines Across All 16 Subject Areas (0 Remaining `catalog_only` Nodes)

All 16 requested STEM and engineering disciplines (plus the shared foundational mathematics & statistics core: `calculus-1` (`0.8.0`), `calculus-2` (`0.8.0`), `calculus-3` (`0.8.0`), `linear-algebra` (`0.6.0`), `differential-equations` (`0.8.0`), `statistics` (`0.10.0`)) now have full authored partial packages across `content/courses/` and `content/curriculum-map.json` (zero remaining `catalog_only` nodes):

| # | Discipline | Authored Packages (86 Total) | Remaining `catalog_only` Nodes |
| ---: | :--- | :--- | :--- |
| 1 | **Biology** | `cell-biology` (`0.62.1`), `genetics` (`0.11.0`), `cell-culture-practice` (`0.5.0`), `geroscience` (`0.13.0`), `physiology` (`0.9.0`), `molecular-biology` (`0.2.0`), `immunology` (`0.2.0`), `stem-cell-biology` (`0.2.0`), `developmental-biology` (`0.2.0`), `microbiology` (`0.2.0`), `cell-culture-stem-cell-lab` (`0.2.0`), `computational-biology-bioinformatics` (`0.2.0`) | — |
| 2 | **Biochemistry** | `biochemistry` (`0.9.0`) | — |
| 3 | **Chemistry** | `general-chemistry-1` (`0.8.0`), `general-chemistry-2` (`0.8.0`), `lab-measurement` (`0.2.0`), `analytical-chemistry` (`0.3.0`), `physical-chemistry` (`0.3.0`) | — |
| 4 | **Organic Chemistry** | `organic-chemistry` (`0.8.0`), `organic-chemistry-2` (`0.2.0`), `medicinal-chemistry` (`0.2.0`) | — |
| 5 | **Physics** | `physics-mechanics` (`0.8.0`), `physics-em` (`0.9.0`), `biophysics` (`0.3.0`), `statistical-quantum-physics` (`0.3.0`), `optics-photonics-microscopy` (`0.2.0`) | — |
| 6 | **Electronics** | `circuits` (`0.9.0`), `circuits-1` (`0.3.0`), `circuits-2` (`0.2.0`), `analog-electronics` (`0.3.0`), `digital-electronics` (`0.2.0`) | — |
| 7 | **Materials Science** | `materials-science` (`0.3.0`), `materials-engineering-fabrication` (`0.4.0`), `biomaterials` (`0.7.1`) | — |
| 8 | **Mechanics** | `statics-materials` (`0.10.0`), `cellular-biomechanics` (`0.6.0`), `statics` (`0.2.0`), `dynamics` (`0.3.0`), `mechanics-of-materials` (`0.3.0`), `mechanical-design` (`0.2.0`) | — |
| 9 | **Thermodynamics** | `transport` (`0.8.0`), `thermodynamics` (`0.3.0`), `fluid-mechanics` (`0.3.0`), `heat-mass-transfer` (`0.3.0`) | — |
| 10 | **Chemical Engineering** | `chemical-engineering-foundations` (`0.4.0`), `chemical-process-design-scale-up` (`0.3.0`), `biotherapeutic-manufacturing` (`0.2.0`) | — |
| 11 | **Biomedical Engineering** | `biomaterials` (`0.7.1`), `bioreactors` (`0.8.0`), `biophysics` (`0.3.0`), `nanomedicine` (`0.3.0`), `lab-biosafety` (`0.2.0`), `regenerative-medicine` (`0.2.0`), `instrumentation-and-sensors` (`0.2.0`), `biomedical-engineering-design` (`0.2.0`), `gene-therapy` (`0.2.0`), `tissue-engineered-drug-discovery` (`0.2.0`), `pharmacology` (`0.3.0`), `drug-discovery-translation` (`0.2.0`), `bioethics` (`0.2.0`), `microfluidics-lab-on-a-chip` (`0.2.0`) | — |
| 12 | **Electrical Engineering** | `signals-control` (`0.7.0`), `circuits` (`0.9.0`), `power-systems-lab-energy` (`0.3.0`), `signals-and-systems` (`0.3.0`), `feedback-control` (`0.3.0`) | — |
| 13 | **Computer Engineering** | `programming` (`0.8.0`), `computer-architecture-embedded-systems` (`0.2.0`), `embedded-systems` (`0.2.0`), `digital-electronics` (`0.2.0`), `numerical-methods` (`0.3.0`), `precalculus` (`0.2.0`), `machine-learning-autonomous-science` (`0.2.0`) | — |
| 14 | **Autonomous Labs & Robotics** | `robotics` (`0.9.1`), `autonomous-labs-automation` (`0.2.0`), `robotics-mechatronics` (`0.3.0`), `engineering-design-experimental-methods` (`0.2.0`), `machine-learning-autonomous-science` (`0.2.0`) | — |
| 15 | **Construction Engineering** | `agriculture-construction-habitats` (`0.16.0`), `construction-engineering` (`0.2.0`), `structural-design-site-systems` (`0.3.0`) | — |
| 16 | **Nuclear Engineering** | `nuclear-engineering` (`0.4.0`), `nuclear-thermal-hydraulics-materials` (`0.4.0`), `radiation-detection-measurement` (`0.4.0`), `nuclear-systems-integration-capstone` (`0.2.0`) | — |
