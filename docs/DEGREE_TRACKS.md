# Goal-Driven Interdisciplinary Degree Tracks

`uniStemCourseSimulators` organizes all **82 authored partial course packages** (`0` remaining `catalog_only` planning nodes; backed by **59** deterministic Study Tools and **32** stateful Bench Practice simulations covering `82/82` packages) into **four goal-driven interdisciplinary degree tracks** in [`content/curriculum-map.json`](../content/curriculum-map.json) and the catalog UI (`CourseCatalog.tsx`).

> **Self-Study & Open-Source Building Notice (Non-Credentialing):**  
> These tracks exist solely for **genuine self-study, quantitative engineering literacy, practical execution, and open-source hardware/software/lab building**. They are **not** university degrees, HR certificates, academic credit, transfer equivalency, or accredited engineering/medical qualifications. All authored packages remain `partial`, `unreviewed`, and `formative-only`, and clinical translation, regulatory approval pathways, commercial distribution, and physical facility/reactor operating authorization remain strictly out of scope.

---

## 1. Track Overview

| Track ID | Title | Primary Capability Goal | Authored vs Queued Mix |
| :--- | :--- | :--- | :--- |
| `track-foundational-stem-engineering-core` | **Foundational STEM & Quantitative Engineering Core** | Build the calculus, linear algebra, differential equations, statistics, chemistry, physics, programming, cell biology, and measurement core needed across all advanced tracks. | 25 authored packages, 0 queued `catalog-only` nodes |
| `track-regenerative-medicine-bioengineering` | **Regenerative Medicine, Anti-Aging & Bioengineering** | Connect molecular/cellular biology, biophysics, biomaterials, bioreactors, nanomedicine, and geroscience to open-source scaffold fabrication, perfusion rigs, and phenotyping assays. | 31 authored packages, 0 queued `catalog-only` nodes |
| `track-autonomous-labs-robotics` | **Autonomous Labs, Instrumentation & Robotics** | Combine multivariable math, E&M, circuits, signals/control, programming, fabrication, biophysics, and robotics with embedded firmware and closed-loop assay automation. | 26 authored packages, 0 queued `catalog-only` nodes |
| `track-lab-facilities-energy-nuclear-materials` | **Lab Facilities, Construction, Energy, Materials & Nuclear Engineering** | Integrate chemistry, mechanics, materials, transport, chemical process design, construction systems, microgrid energy budgeting, and nuclear engineering for low-cost facility and energy design literacy. | 29 authored packages, 0 queued `catalog-only` nodes |

---

## 2. Detailed Track Specifications

### 2.1 `track-foundational-stem-engineering-core` — Foundational STEM & Quantitative Engineering Core

- **Capability Goal:** Establish rigorous quantitative fluency across calculus, linear algebra, differential equations, statistics, general & organic chemistry, biochemistry, classical mechanics, electromagnetism, materials science, programming, cell biology, and bench metrology so learners can enter bioengineering, robotics, energy, or nuclear engineering tracks without hand-waving.
- **Non-Credentialing Framing:** Self-study preparation and open-source bench metrology foundation; provides no degree, HR certificate, transfer credit, or accredited prerequisite standing.
- **Staged Progression:**
  - **Foundation:** `precalculus` (`0.2.0`), `calculus-1` (`0.8.0`), `calculus-2` (`0.8.0`), `linear-algebra` (`0.6.0`), `general-chemistry-1` (`0.8.0`), `physics-mechanics` (`0.8.0`), `programming` (`0.8.0`), `cell-biology` (`0.62.1`), `lab-measurement` (`0.2.0`).
  - **Core:** `calculus-3` (`0.8.0`), `differential-equations` (`0.8.0`), `statistics` (`0.10.0`), `general-chemistry-2` (`0.8.0`), `organic-chemistry` (`0.8.0`), `biochemistry` (`0.9.0`), `physics-em` (`0.9.0`), `materials-science` (`0.3.0`), `circuits-1` (`0.2.0`).
  - **Advanced:** `numerical-methods` (`0.2.0`), `organic-chemistry-2` (`0.2.0`), `statics` (`0.2.0`), `dynamics` (`0.2.0`), `thermodynamics` (`0.3.0`), `mechanics-of-materials` (`0.2.0`), `statistical-quantum-physics` (`0.3.0`).
- **Open-Source & Cost-Reducing Hands-On Projects:**
  1. **Low-Cost Metrology & Open-Source Bench Calibration:** Reproducible volumetric, gravimetric, and spectrophotometric verification protocols using off-the-shelf balances, open-source microcontrollers, and synthetic uncertainty ledgers instead of proprietary calibration contracts (`lab-measurement`, `programming`, `statistics`).
  2. **Open-Source Sensor & DAQ Bench Harness:** Low-cost signal-conditioning, voltage-divider, and calibration-curve acquisition harness built from commodity op-amps and microcontroller ADCs (`circuits`, `programming`).

---

### 2.2 `track-regenerative-medicine-bioengineering` — Regenerative Medicine, Anti-Aging & Bioengineering

- **Capability Goal:** Develop quantitative, mechanistic capability spanning cell/molecular biology, biophysics, scaffold fabrication, bioreactor oxygen transport, nanocarrier delivery, and aging biology—supporting open-source tissue-engineering hardware and reproducible assay workflows.
- **Non-Credentialing Framing:** Designed for independent scientific literacy and open-source bench tool prototyping; grants no clinical, medical, regulatory, HR certificate, or academic credit standing. Clinical translation, human dosing, FDA/EMA regulatory approval, and commercialization remain out of scope.
- **Staged Progression:**
  - **Foundation:** `cell-biology` (`0.62.1`), `biochemistry` (`0.9.0`), `genetics` (`0.11.0`), `general-chemistry-2` (`0.8.0`), `organic-chemistry` (`0.8.0`), `statistics` (`0.10.0`), `lab-measurement` (`0.2.0`), `lab-biosafety` (`0.2.0`), `microbiology` (`0.2.0`).
  - **Core:** `physiology` (`0.9.0`), `biophysics` (`0.3.0`), `biomaterials` (`0.7.1`), `cellular-biomechanics` (`0.6.0`), `bioreactors` (`0.8.0`), `nanomedicine` (`0.3.0`), `cell-culture-practice` (`0.5.0`), `geroscience` (`0.13.0`).
  - **Advanced:** `molecular-biology` (`0.2.0`), `immunology` (`0.2.0`), `stem-cell-biology` (`0.2.0`), `regenerative-medicine` (`0.2.0`), `developmental-biology` (`0.2.0`), `gene-therapy` (`0.2.0`), `tissue-engineered-drug-discovery` (`0.2.0`), `biotherapeutic-manufacturing` (`0.2.0`), `cell-culture-stem-cell-lab` (`0.2.0`), `bioethics` (`0.2.0`), `medicinal-chemistry` (`0.2.0`), `pharmacology` (`0.2.0`), `drug-discovery-translation` (`0.2.0`), `biomedical-engineering-design` (`0.2.0`).
- **Open-Source & Cost-Reducing Hands-On Projects:**
  1. **DIY Open-Source Bioprinter & Scaffold Fabrication:** Adapting commodity 3-axis motion stages, syringe pumps, and rheology-verified hydrogel formulations to fabricate porous scaffolds at a fraction of commercial bioprinter cost (`biomaterials`, `materials-engineering-fabrication`; link-only context: `owner-bioprinting-workbench`).
  2. **Open-Source Perfusion Bioreactor & Oxygen-Probe Rig:** Modular autoclavable perfusion chambers, peristaltic flow loops, and optical/electrochemical dissolved-oxygen monitoring using open BOMs (`bioreactors`, `transport`; link-only context: `owner-bioprinting-workbench`).
  3. **Low-Cost Cell-Phenotyping & Regenerative Assay Pipeline:** Standardized brightfield/hemocytometer counting, viability verification, and reproducible surrogate-endpoint auditing pipelines (`cell-culture-practice`, `geroscience`; link-only context: `owner-regen-workbench`).

---

### 2.3 `track-autonomous-labs-robotics` — Autonomous Labs, Instrumentation & Robotics

- **Capability Goal:** Train builders to design and verify sensor-rich mechatronic systems, embedded firmware, kinematic manipulators, and closed-loop automated laboratory rigs capable of reproducible liquid handling and assay execution.
- **Non-Credentialing Framing:** Focused on self-study mastery and open-source laboratory automation builds; confers no engineering license, HR certificate, academic credit, or physical robot safety certification.
- **Staged Progression:**
  - **Foundation:** `calculus-3` (`0.8.0`), `linear-algebra` (`0.6.0`), `differential-equations` (`0.8.0`), `physics-mechanics` (`0.8.0`), `physics-em` (`0.9.0`), `programming` (`0.8.0`), `statistics` (`0.10.0`), `lab-measurement` (`0.2.0`).
  - **Core:** `circuits` (`0.9.0`), `signals-control` (`0.7.0`), `robotics` (`0.9.1`), `materials-engineering-fabrication` (`0.4.0`), `biophysics` (`0.3.0`).
  - **Advanced:** `computer-architecture-embedded-systems` (`0.2.0`), `autonomous-labs-automation` (`0.2.0`), `circuits-1` (`0.2.0`), `circuits-2` (`0.2.0`), `analog-electronics` (`0.2.0`), `digital-electronics` (`0.2.0`), `embedded-systems` (`0.2.0`), `signals-and-systems` (`0.2.0`), `feedback-control` (`0.3.0`), `instrumentation-and-sensors` (`0.2.0`), `mechanical-design` (`0.2.0`), `robotics-mechatronics` (`0.3.0`), `engineering-design-experimental-methods` (`0.2.0`).
- **Open-Source & Cost-Reducing Hands-On Projects:**
  1. **Open-Source Liquid-Handling & Closed-Loop Assay Automation:** Commodity stepper gantries, gravimetric feedback, and sensor-verified liquid transfer replacing expensive proprietary automated workstations (`autonomous-labs-automation`, `robotics`, `circuits`; link-only context: `owner-bioprinting-workbench`, `owner-regen-workbench`).
  2. **Modular Manipulator & CAD-to-Control Benchtop Hardware:** Parameterized CAD-to-simulation mechanisms, tolerance-checked fabrication parts, and bounded trajectory controllers (`robotics`, `materials-engineering-fabrication`; link-only context: `owner-machine-cad-agent`, `owner-humanoid-robotics`).

---

### 2.4 `track-lab-facilities-energy-nuclear-materials` — Lab Facilities, Construction, Energy, Materials & Nuclear Engineering

- **Capability Goal:** Equip learners to analyze and prototype modular laboratory structures, closed-loop utilities, local material testing, microgrid/storage energy budgets, chemical process recovery, and nuclear reactor/radiation-shielding physics.
- **Non-Credentialing Framing:** Built for independent technical literacy and open-source facility/energy modeling; provides no structural PE stamp, nuclear operating license, HR certificate, or academic credit.
- **Staged Progression:**
  - **Foundation:** `calculus-1` (`0.8.0`), `calculus-2` (`0.8.0`), `calculus-3` (`0.8.0`), `differential-equations` (`0.8.0`), `general-chemistry-1` (`0.8.0`), `general-chemistry-2` (`0.8.0`), `physics-mechanics` (`0.8.0`), `physics-em` (`0.9.0`), `programming` (`0.8.0`).
  - **Core:** `statics-materials` (`0.10.0`), `materials-science` (`0.3.0`), `materials-engineering-fabrication` (`0.4.0`), `transport` (`0.8.0`), `chemical-engineering-foundations` (`0.3.0`), `chemical-process-design-scale-up` (`0.3.0`), `agriculture-construction-habitats` (`0.16.0`), `lab-biosafety` (`0.2.0`).
  - **Advanced:** `thermodynamics` (`0.3.0`), `construction-engineering` (`0.2.0`), `nuclear-engineering` (`0.3.0`), `power-systems-lab-energy` (`0.2.0`), `analytical-chemistry` (`0.2.0`), `fluid-mechanics` (`0.3.0`), `heat-mass-transfer` (`0.3.0`), `nuclear-thermal-hydraulics-materials` (`0.3.0`), `physical-chemistry` (`0.2.0`), `mechanics-of-materials` (`0.2.0`), `structural-design-site-systems` (`0.2.0`), `radiation-detection-measurement` (`0.3.0`), `nuclear-systems-integration-capstone` (`0.1.0`).
- **Open-Source & Cost-Reducing Hands-On Projects:**
  1. **Open-Source Modular Lab & Closed-Loop Habitat Build:** Containerized/modular lab framing, water-recovery accounting, and open-source construction tooling for lower-cost research workspaces (`agriculture-construction-habitats`, `construction-engineering`; link-only context: `owner-open-construction-equipment`, `owner-habitat-resource-sandbox`).
  2. **Microgrid Energy-Budget, Heat-Recovery & Thermal-Hydraulics Sizing:** Coupled solar/storage outage budgets, waste-heat recovery loops, and steady-state thermal-hydraulic sizing models (`transport`, `power-systems-lab-energy`, `nuclear-thermal-hydraulics-materials`, `chemical-process-design-scale-up`).
  3. **Local Materials Testing & Low-Cost Equipment Sourcing:** Open-hardware mechanical/corrosion test coupons, tolerance stack verification, and salvage/commodity sourcing audits (`materials-science`, `materials-engineering-fabrication`, `statics-materials`).
  4. **Synthetic Counting, Spectroscopy & Shield-Transmission Audit:** Spreadsheet-level peak calibration, counting-statistics/MDA, dead-time correction, and transmission checks for teaching detectors, using synthetic data only and no sealed-source handling or radiation-protection authorization (`radiation-detection-measurement`; link-only context: `owner-regen-workbench`).
  5. **Synthetic Nuclear-Systems Integration Capstone:** An eight-week boundary, neutronics/burnup, thermal-hydraulic margin, fuel-pin, shielding/detection, fuel-cycle ledger and identifiability audit combining synthetic CSV tables, a guided rehearsal, five zero-point project milestones and a design-review memo (`nuclear-systems-integration-capstone`; prerequisites `nuclear-engineering`, `nuclear-thermal-hydraulics-materials`, `radiation-detection-measurement`).

---

## 3. Authored Disciplines Across All 16 Subject Areas (0 Remaining `catalog_only` Nodes)

All 16 requested STEM and engineering disciplines now have full authored partial packages across `content/courses/` and `content/curriculum-map.json` (zero remaining `catalog_only` nodes):

| # | Discipline | Authored Packages (82 Total) | Remaining `catalog_only` Nodes |
| ---: | :--- | :--- | :--- |
| 1 | **Biology** | `cell-biology` (`0.62.1`), `genetics` (`0.11.0`), `cell-culture-practice` (`0.5.0`), `geroscience` (`0.13.0`), `physiology` (`0.9.0`), `molecular-biology` (`0.2.0`), `immunology` (`0.2.0`), `stem-cell-biology` (`0.2.0`), `developmental-biology` (`0.2.0`), `microbiology` (`0.2.0`), `cell-culture-stem-cell-lab` (`0.2.0`) | — |
| 2 | **Biochemistry** | `biochemistry` (`0.9.0`) | — |
| 3 | **Chemistry** | `general-chemistry-1` (`0.8.0`), `general-chemistry-2` (`0.8.0`), `lab-measurement` (`0.2.0`), `analytical-chemistry` (`0.2.0`), `physical-chemistry` (`0.2.0`) | — |
| 4 | **Organic Chemistry** | `organic-chemistry` (`0.8.0`), `organic-chemistry-2` (`0.2.0`), `medicinal-chemistry` (`0.2.0`) | — |
| 5 | **Physics** | `physics-mechanics` (`0.8.0`), `physics-em` (`0.9.0`), `biophysics` (`0.3.0`), `statistical-quantum-physics` (`0.3.0`) | — |
| 6 | **Electronics** | `circuits` (`0.9.0`), `circuits-1` (`0.2.0`), `circuits-2` (`0.2.0`), `analog-electronics` (`0.2.0`), `digital-electronics` (`0.2.0`) | — |
| 7 | **Materials Science** | `materials-science` (`0.3.0`), `materials-engineering-fabrication` (`0.4.0`), `biomaterials` (`0.7.1`) | — |
| 8 | **Mechanics** | `statics-materials` (`0.10.0`), `cellular-biomechanics` (`0.6.0`), `statics` (`0.2.0`), `dynamics` (`0.2.0`), `mechanics-of-materials` (`0.2.0`), `mechanical-design` (`0.2.0`) | — |
| 9 | **Thermodynamics** | `transport` (`0.8.0`), `thermodynamics` (`0.3.0`), `fluid-mechanics` (`0.3.0`), `heat-mass-transfer` (`0.3.0`) | — |
| 10 | **Chemical Engineering** | `chemical-engineering-foundations` (`0.3.0`), `chemical-process-design-scale-up` (`0.3.0`), `biotherapeutic-manufacturing` (`0.2.0`) | — |
| 11 | **Biomedical Engineering** | `biomaterials` (`0.7.1`), `bioreactors` (`0.8.0`), `biophysics` (`0.3.0`), `nanomedicine` (`0.3.0`), `lab-biosafety` (`0.2.0`), `regenerative-medicine` (`0.2.0`), `instrumentation-and-sensors` (`0.2.0`), `biomedical-engineering-design` (`0.2.0`), `gene-therapy` (`0.2.0`), `tissue-engineered-drug-discovery` (`0.2.0`), `pharmacology` (`0.2.0`), `drug-discovery-translation` (`0.2.0`), `bioethics` (`0.2.0`) | — |
| 12 | **Electrical Engineering** | `signals-control` (`0.7.0`), `circuits` (`0.9.0`), `power-systems-lab-energy` (`0.2.0`), `signals-and-systems` (`0.2.0`), `feedback-control` (`0.3.0`) | — |
| 13 | **Computer Engineering** | `programming` (`0.8.0`), `computer-architecture-embedded-systems` (`0.2.0`), `embedded-systems` (`0.2.0`), `digital-electronics` (`0.2.0`), `numerical-methods` (`0.2.0`), `precalculus` (`0.2.0`) | — |
| 14 | **Autonomous Labs & Robotics** | `robotics` (`0.9.1`), `autonomous-labs-automation` (`0.2.0`), `robotics-mechatronics` (`0.3.0`), `engineering-design-experimental-methods` (`0.2.0`) | — |
| 15 | **Construction Engineering** | `agriculture-construction-habitats` (`0.16.0`), `construction-engineering` (`0.2.0`), `structural-design-site-systems` (`0.2.0`) | — |
| 16 | **Nuclear Engineering** | `nuclear-engineering` (`0.3.0`), `nuclear-thermal-hydraulics-materials` (`0.3.0`), `radiation-detection-measurement` (`0.3.0`), `nuclear-systems-integration-capstone` (`0.1.0`) | — |
