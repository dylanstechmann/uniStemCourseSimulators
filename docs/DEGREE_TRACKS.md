# Goal-Driven Interdisciplinary Degree Tracks

`uniStemCourseSimulators` organizes authored courses and queued planning nodes into **four goal-driven interdisciplinary degree tracks** in [`content/curriculum-map.json`](../content/curriculum-map.json) and the catalog UI (`CourseCatalog.tsx`).

> **Self-Study & Open-Source Building Notice (Non-Credentialing):**  
> These tracks exist solely for **genuine self-study, quantitative engineering literacy, practical execution, and open-source hardware/software/lab building**. They are **not** university degrees, HR certificates, academic credit, transfer equivalency, or accredited engineering/medical qualifications. All authored packages remain `partial`, `unreviewed`, and `formative-only`, and clinical translation, regulatory approval pathways, commercial distribution, and physical facility/reactor operating authorization remain strictly out of scope.

---

## 1. Track Overview

| Track ID | Title | Primary Capability Goal | Authored vs Queued Mix |
| :--- | :--- | :--- | :--- |
| `track-foundational-stem-engineering-core` | **Foundational STEM & Quantitative Engineering Core** | Build the calculus, linear algebra, differential equations, statistics, chemistry, physics, programming, cell biology, and measurement core needed across all advanced tracks. | 18 authored packages, 5 queued `catalog-only` nodes |
| `track-regenerative-medicine-bioengineering` | **Regenerative Medicine, Anti-Aging & Bioengineering** | Connect molecular/cellular biology, biophysics, biomaterials, bioreactors, nanomedicine, and geroscience to open-source scaffold fabrication, perfusion rigs, and phenotyping assays. | 20 authored packages, 6 queued `catalog-only` nodes |
| `track-autonomous-labs-robotics` | **Autonomous Labs, Instrumentation & Robotics** | Combine multivariable math, E&M, circuits, signals/control, programming, fabrication, biophysics, and robotics with embedded firmware and closed-loop assay automation. | 15 authored packages, 11 queued `catalog-only` nodes |
| `track-lab-facilities-energy-nuclear-materials` | **Lab Facilities, Construction, Energy, Materials & Nuclear Engineering** | Integrate chemistry, mechanics, materials, transport, chemical process design, construction systems, microgrid energy budgeting, and nuclear engineering for low-cost facility and energy design literacy. | 22 authored packages, 4 queued `catalog-only` nodes |

---

## 2. Detailed Track Specifications

### 2.1 `track-foundational-stem-engineering-core` — Foundational STEM & Quantitative Engineering Core

- **Capability Goal:** Establish rigorous quantitative fluency across calculus, linear algebra, differential equations, statistics, general & organic chemistry, biochemistry, classical mechanics, electromagnetism, materials science, programming, cell biology, and bench metrology so learners can enter bioengineering, robotics, energy, or nuclear engineering tracks without hand-waving.
- **Non-Credentialing Framing:** Self-study preparation and open-source bench metrology foundation; provides no degree, HR certificate, transfer credit, or accredited prerequisite standing.
- **Staged Progression:**
  - **Foundation:** `precalculus` *(queued)*, `calculus-1`, `calculus-2`, `linear-algebra`, `general-chemistry-1`, `physics-mechanics`, `programming`, `cell-biology`, `lab-measurement`.
  - **Core:** `calculus-3`, `differential-equations`, `statistics`, `general-chemistry-2`, `organic-chemistry`, `biochemistry` (`0.8.0`), `physics-em`, `materials-science` (`0.2.0`), `circuits-1` *(queued)*.
  - **Advanced & Queued:** `numerical-methods` *(queued)*, `organic-chemistry-2` *(Wave 2 `0.1.0`)*, `statics` *(queued)*, `dynamics` *(queued)*, `thermodynamics` *(Wave 2 `0.1.0`)*.
- **Open-Source & Cost-Reducing Hands-On Projects:**
  1. **Low-Cost Metrology & Open-Source Bench Calibration:** Reproducible volumetric, gravimetric, and spectrophotometric verification protocols using off-the-shelf balances, open-source microcontrollers, and synthetic uncertainty ledgers instead of proprietary calibration contracts (`lab-measurement`, `programming`, `statistics`).
  2. **Open-Source Sensor & DAQ Bench Harness:** Low-cost signal-conditioning, voltage-divider, and calibration-curve acquisition harness built from commodity op-amps and microcontroller ADCs (`circuits`, `programming`; link-only context: `owner-perfusion-calibration-lab`).

---

### 2.2 `track-regenerative-medicine-bioengineering` — Regenerative Medicine, Anti-Aging & Bioengineering

- **Capability Goal:** Develop quantitative, mechanistic capability spanning cell/molecular biology, biophysics, scaffold fabrication, bioreactor oxygen transport, nanocarrier delivery, and aging biology—supporting open-source tissue-engineering hardware and reproducible assay workflows.
- **Non-Credentialing Framing:** Designed for independent scientific literacy and open-source bench tool prototyping; grants no clinical, medical, regulatory, HR certificate, or academic credit standing. Clinical translation, human dosing, FDA/EMA regulatory approval, and commercialization remain out of scope.
- **Staged Progression:**
  - **Foundation:** `cell-biology`, `biochemistry`, `genetics`, `general-chemistry-2`, `organic-chemistry`, `statistics`, `lab-measurement`, `lab-biosafety`.
  - **Core:** `physiology`, `biophysics` *(initial batch `0.1.0`)*, `biomaterials` *(initial batch `0.6.0`)*, `cellular-biomechanics`, `bioreactors`, `nanomedicine` *(initial batch `0.1.0`)*, `cell-culture-practice`, `geroscience`.
  - **Advanced & Queued:** `molecular-biology` *(Wave 2 `0.1.0`)*, `immunology` *(Wave 2 `0.1.0`)*, `stem-cell-biology` *(Wave 2 `0.1.0`)*, `regenerative-medicine` *(Wave 2 `0.1.0`)*, `developmental-biology`, `gene-therapy`, `tissue-engineered-drug-discovery`, `biotherapeutic-manufacturing`, `cell-culture-stem-cell-lab`, `bioethics` *(queued `catalog-only` nodes)*.
- **Open-Source & Cost-Reducing Hands-On Projects:**
  1. **DIY Open-Source Bioprinter & Scaffold Fabrication:** Adapting commodity 3-axis motion stages, syringe pumps, and rheology-verified hydrogel formulations to fabricate porous scaffolds at a fraction of commercial bioprinter cost (`biomaterials`, `materials-engineering-fabrication`; link-only context: `owner-bioprinting-workbench`).
  2. **Open-Source Perfusion Bioreactor & Oxygen-Probe Rig:** Modular autoclavable perfusion chambers, peristaltic flow loops, and optical/electrochemical dissolved-oxygen monitoring using open BOMs (`bioreactors`, `transport`; link-only context: `owner-open-perfusion-rig`, `owner-perfusion-calibration-lab`).
  3. **Low-Cost Cell-Phenotyping & Regenerative Assay Pipeline:** Standardized brightfield/hemocytometer counting, viability verification, and reproducible surrogate-endpoint auditing pipelines (`cell-culture-practice`, `geroscience`; link-only context: `owner-regen-workbench`, `owner-organoid-phenotyping`).

---

### 2.3 `track-autonomous-labs-robotics` — Autonomous Labs, Instrumentation & Robotics

- **Capability Goal:** Train builders to design and verify sensor-rich mechatronic systems, embedded firmware, kinematic manipulators, and closed-loop automated laboratory rigs capable of reproducible liquid handling and assay execution.
- **Non-Credentialing Framing:** Focused on self-study mastery and open-source laboratory automation builds; confers no engineering license, HR certificate, academic credit, or physical robot safety certification.
- **Staged Progression:**
  - **Foundation:** `calculus-3`, `linear-algebra`, `differential-equations`, `physics-mechanics`, `physics-em`, `programming`, `statistics`, `lab-measurement`.
  - **Core:** `circuits`, `signals-control`, `robotics`, `materials-engineering-fabrication`, `biophysics` *(initial batch `0.1.0`)*.
  - **Advanced & Queued:** `computer-architecture-embedded-systems` *(Wave 2 `0.1.0`)*, `autonomous-labs-automation` *(Wave 2 `0.1.0`)*, `circuits-1`, `circuits-2`, `analog-electronics`, `digital-electronics`, `embedded-systems`, `signals-and-systems`, `feedback-control`, `instrumentation-and-sensors`, `mechanical-design`, `robotics-mechatronics`, `engineering-design-experimental-methods` *(queued `catalog-only` nodes)*.
- **Open-Source & Cost-Reducing Hands-On Projects:**
  1. **Open-Source Liquid-Handling & Closed-Loop Assay Automation:** Commodity stepper gantries, gravimetric feedback, and sensor-verified liquid transfer replacing expensive proprietary automated workstations (`autonomous-labs-automation`, `robotics`, `circuits`; link-only context: `owner-perfusion-calibration-lab`, `owner-organoid-oxygen-lab`).
  2. **Modular Manipulator & CAD-to-Control Benchtop Hardware:** Parameterized CAD-to-simulation mechanisms, tolerance-checked fabrication parts, and bounded trajectory controllers (`robotics`, `materials-engineering-fabrication`; link-only context: `owner-machine-cad-agent`, `owner-humanoid-robotics`).

---

### 2.4 `track-lab-facilities-energy-nuclear-materials` — Lab Facilities, Construction, Energy, Materials & Nuclear Engineering

- **Capability Goal:** Equip learners to analyze and prototype modular laboratory structures, closed-loop utilities, local material testing, microgrid/storage energy budgets, chemical process recovery, and nuclear reactor/radiation-shielding physics.
- **Non-Credentialing Framing:** Built for independent technical literacy and open-source facility/energy modeling; provides no structural PE stamp, nuclear operating license, HR certificate, or academic credit.
- **Staged Progression:**
  - **Foundation:** `calculus-1`, `calculus-2`, `calculus-3`, `differential-equations`, `general-chemistry-1`, `general-chemistry-2`, `physics-mechanics`, `physics-em`, `programming`.
  - **Core:** `statics-materials`, `materials-science` (`0.2.0`), `materials-engineering-fabrication` (`0.3.0`), `transport`, `chemical-engineering-foundations` (`0.2.0`), `chemical-process-design-scale-up`, `agriculture-construction-habitats`, `lab-biosafety`.
  - **Advanced & Queued:** `thermodynamics` *(Wave 2 `0.1.0`)*, `construction-engineering` *(Wave 2 `0.1.0`)*, `nuclear-engineering` *(Wave 2 `0.1.0`)*, `power-systems-lab-energy` *(Wave 2 `0.1.0`)*, `analytical-chemistry` *(Wave 2 `0.1.0`)*, `fluid-mechanics`, `heat-mass-transfer`, `nuclear-thermal-hydraulics-materials`, `physical-chemistry` *(queued `catalog-only` nodes)*.
- **Open-Source & Cost-Reducing Hands-On Projects:**
  1. **Open-Source Modular Lab & Closed-Loop Habitat Build:** Containerized/modular lab framing, water-recovery accounting, and open-source construction tooling for lower-cost research workspaces (`agriculture-construction-habitats`, `construction-engineering`; link-only context: `owner-open-construction-equipment`, `owner-habitat-resource-sandbox`).
  2. **Microgrid Energy-Budget, Heat-Recovery & Thermal-Hydraulics Sizing:** Coupled solar/storage outage budgets, waste-heat recovery loops, and steady-state thermal-hydraulic sizing models (`transport`, `power-systems-lab-energy`, `nuclear-thermal-hydraulics-materials`, `chemical-process-design-scale-up`).
  3. **Local Materials Testing & Low-Cost Equipment Sourcing:** Open-hardware mechanical/corrosion test coupons, tolerance stack verification, and salvage/commodity sourcing audits (`materials-science`, `materials-engineering-fabrication`, `statics-materials`).

---

## 3. Queued Disciplines Across All 16 Subject Areas

All 16 requested STEM and engineering disciplines are represented across authored packages, queued `catalog_only` nodes in `content/curriculum-map.json`, and Wave-2 backlog proposals in [PARALLEL_AUTHORING_PLAN.md](PARALLEL_AUTHORING_PLAN.md):

| # | Discipline | Authored Packages (Current / Initial Batch) | Queued `catalog_only` Nodes in `curriculum-map.json` | Wave-2 Future Proposals *(not yet in `catalog_only`)* |
| ---: | :--- | :--- | :--- | :--- |
| 1 | **Biology** | `cell-biology`, `genetics`, `cell-culture-practice`, `geroscience`, `physiology`, `molecular-biology` *(Wave 2)*, `immunology` *(Wave 2)*, `stem-cell-biology` *(Wave 2)* | `developmental-biology`, `microbiology`, `cell-culture-stem-cell-lab` | — |
| 2 | **Biochemistry** | `biochemistry` (`0.8.0`) | — | — |
| 3 | **Chemistry** | `general-chemistry-1`, `general-chemistry-2`, `lab-measurement`, `analytical-chemistry` *(Wave 2)* | `physical-chemistry` | — |
| 4 | **Organic Chemistry** | `organic-chemistry`, `organic-chemistry-2` *(Wave 2)* | `medicinal-chemistry` | — |
| 5 | **Physics** | `physics-mechanics`, `physics-em`, `biophysics` | — | `statistical-quantum-physics` |
| 6 | **Electronics** | `circuits` | `circuits-1`, `circuits-2`, `analog-electronics`, `digital-electronics` | — |
| 7 | **Materials Science** | `materials-science` (`0.2.0`), `materials-engineering-fabrication` (`0.3.0`), `biomaterials` (`0.6.0`) | — | — |
| 8 | **Mechanics** | `statics-materials`, `cellular-biomechanics` | `statics`, `dynamics`, `mechanics-of-materials`, `mechanical-design` | — |
| 9 | **Thermodynamics** | `transport`, `thermodynamics` *(Wave 2)* | `fluid-mechanics`, `heat-mass-transfer` | — |
| 10 | **Chemical Engineering** | `chemical-engineering-foundations` (`0.2.0`), `chemical-process-design-scale-up` | `biotherapeutic-manufacturing` | — |
| 11 | **Biomedical Engineering** | `biomaterials`, `bioreactors`, `biophysics`, `nanomedicine`, `lab-biosafety`, `regenerative-medicine` *(Wave 2)* | `instrumentation-and-sensors`, `biomedical-engineering-design`, `gene-therapy`, `tissue-engineered-drug-discovery`, `pharmacology`, `drug-discovery-translation`, `bioethics` | — |
| 12 | **Electrical Engineering** | `signals-control`, `circuits`, `power-systems-lab-energy` *(Wave 2)* | `signals-and-systems`, `feedback-control` | — |
| 13 | **Computer Engineering** | `programming`, `computer-architecture-embedded-systems` *(Wave 2)* | `embedded-systems`, `digital-electronics`, `numerical-methods` | — |
| 14 | **Autonomous Labs & Robotics** | `robotics`, `autonomous-labs-automation` *(Wave 2)* | `robotics-mechatronics`, `engineering-design-experimental-methods` | — |
| 15 | **Construction Engineering** | `agriculture-construction-habitats`, `construction-engineering` *(Wave 2)* | — | `structural-design-site-systems` |
| 16 | **Nuclear Engineering** | `nuclear-engineering` *(Wave 2)* | `nuclear-thermal-hydraulics-materials` | — |
