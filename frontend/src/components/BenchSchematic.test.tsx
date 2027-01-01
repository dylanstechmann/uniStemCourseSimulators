import { render, screen } from "@testing-library/react";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { beforeAll, describe, expect, it } from "vitest";
import {
  benchCatalog,
  benchCategories,
  benchProtocolsForCourse,
} from "../benchCatalog";
import type { BenchRun } from "../types";
import BenchSchematic, { SCHEMATIC_PROTOCOLS } from "./BenchSchematic";
import { SCHEMATIC_GROUP_BY_PROTOCOL } from "./benchSchematics/registry";

function makeRun(
  protocol_id: string,
  panels: BenchRun["panels"],
  log: BenchRun["log"] = [],
): BenchRun {
  return {
    protocol_id,
    protocol_version: "0.1.0",
    seed: 1,
    mode: "guided",
    finished: false,
    clock_minutes: 3.5,
    panels,
    log,
    guidance: [],
    debrief: null,
  };
}

describe("BenchSchematic", () => {
  beforeAll(async () => {
    await Promise.all([
      import("./benchSchematics/hardwareViews"),
      import("./benchSchematics/wave7EngineeringViews"),
      import("./benchSchematics/wetLabCoreViews"),
      import("./benchSchematics/wetLabCultureViews"),
      import("./benchSchematics/wave9EngineeringViews"),
      import("./benchSchematics/wave10CoreScienceViews"),
      import("./benchSchematics/wave15OpticsMicrofluidicsViews"),
      import("./benchSchematics/wave16HardwareEnergyViews"),
      import("./benchSchematics/wave17MicrosystemsWaterViews"),
      import("./benchSchematics/wave18PowerImagingViews"),
      import("./benchSchematics/wave19AnalyticalControlViews"),
      import("./benchSchematics/wave20FrontierHardwareViews"),
      import("./benchSchematics/wave21FrontierLabsViews"),
      import("./benchSchematics/wave22ProteinEditingViews"),
      import("./benchSchematics/wave22CellTherapyViews"),
    ]);
  }, 30_000);

  it("renders nothing for unknown protocols and registers all 53 schematic protocols", () => {
    expect(SCHEMATIC_PROTOCOLS.size).toBe(53);
    const { container } = render(
      <BenchSchematic run={makeRun("nonexistent-bench-protocol", [])} />,
    );
    expect(container.firstChild).toBeNull();
  });

  it("renders shielding test bay with interlock fail and over-limit seam station from visible state", async () => {
    render(
      <BenchSchematic
        run={makeRun("synthetic-radiation-shielding-interlock-audit", [
          {
            title: "Synthetic test-bay status",
            rows: [
              ["Active survey meter", "backup (check-source verified)"],
              ["Ambient background logged", "yes"],
              ["Door interlock test", "FAIL (permissive stayed active!)"],
              ["Synthetic test shutter", "TEST-OPEN"],
              ["Bay lock-out tag", "APPLIED (locked out)"],
              ["Boundary rate limit (synthetic)", "≤ 2 units/h"],
            ],
          },
          {
            title:
              "Active-shutter boundary survey readings (synthetic units/h)",
            rows: [
              ["east-seam", "4.820 units/h (backup meter)"],
              ["control-desk", "0.210 units/h (backup meter)"],
            ],
          },
        ])}
      />,
    );
    expect(
      await screen.findByRole("img", {
        name: "Synthetic test-bay & perimeter survey schematic",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText(/4\.820 u\/h HIGH!/)).toBeInTheDocument();
    expect(screen.getByText("Interlock: FAIL")).toBeInTheDocument();
    expect(screen.getByText("Lock-out: APPLIED")).toBeInTheDocument();
  });

  it("renders op-amp bench oscilloscope ringing and PSU CC clamp from visible log events", async () => {
    render(
      <BenchSchematic
        run={makeRun(
          "electronic-bench-power-and-opamp-triage",
          [
            {
              title: "Synthetic electronics bench",
              rows: [
                ["Bench PSU current limit", "30 mA (configured)"],
                ["Dual ±12 V rails", "ENABLED"],
                ["Quiescent current checked", "yes"],
                ["DC output offset probed", "yes"],
                ["1 kHz test sine (100 mVpk)", "ACTIVE"],
                ["Oscilloscope output probed", "yes"],
                ["Decoupling/feedback inspected", "no"],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "measure_scope_output",
              label: "Measure scope output",
              params: {},
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Scope shows 2.4 MHz, 3.8 Vpk sustained high-frequency ringing superimposed on output!",
                  data: { vpk_v: 3.8, ringing_mhz: 2.4 },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(
      await screen.findByRole("img", {
        name: "Synthetic electronics bench & oscilloscope schematic",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText("Scope: 2.4 MHz HF ringing!")).toBeInTheDocument();
  });

  it("renders a clean 1 kHz sine trace even when readout text mentions zero HF ringing", async () => {
    render(
      <BenchSchematic
        run={makeRun(
          "electronic-bench-power-and-opamp-triage",
          [
            {
              title: "Synthetic electronics bench",
              rows: [
                ["Bench PSU current limit", "25 mA (configured)"],
                ["Dual ±12 V rails", "ENABLED"],
                ["Quiescent current checked", "yes"],
                ["DC output offset probed", "yes"],
                ["1 kHz test sine (100 mVpk)", "ACTIVE"],
                ["Oscilloscope output probed", "yes"],
                ["Decoupling/feedback inspected", "no"],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "measure_scope_output",
              label: "Measure scope output",
              params: {},
              clock_minutes: 2.5,
              events: [
                {
                  kind: "readout",
                  text: "Scope measures clean 1 kHz sine at 1.004 Vpk (closed-loop gain 10.04 V/V; nominal 10.0 V/V, zero HF ringing).",
                  data: { vpk_v: 1.004, gain: 10.04 },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(
      await screen.findByText("Scope: Clean 1 kHz (gain 10.04×)"),
    ).toBeInTheDocument();
    expect(screen.queryByText(/HF ringing!/)).toBeNull();
  });

  it("renders bioreactor DO gauge, sparger fouling alert, and kLa readout", async () => {
    render(
      <BenchSchematic
        run={makeRun(
          "bioreactor-dissolved-oxygen-cascade",
          [
            {
              title: "Synthetic stirred-tank bioreactor",
              rows: [
                ["DO probe zero (N₂) calibrated", "yes"],
                ["DO probe span (air) calibrated", "yes"],
                ["Sparger backpressure checked", "yes"],
                ["Agitation setpoint", "105 rpm (tip speed 0.55 m/s)"],
                ["Sparge aeration setpoint", "0.120 vvm"],
                ["kLa tests logged", "1"],
                ["Culture DO/viability samples", "1"],
              ],
            },
            {
              title: "Recent DO & viability samples",
              rows: [["Sample #1", "DO=46.5%, synthetic viability=95.0%"]],
            },
          ],
          [
            {
              index: 0,
              name: "check_sparger_backpressure",
              label: "Check sparger backpressure",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Inlet sparger differential backpressure reads 48.2 kPa (limit ≤ 25 kPa — ELEVATED — sparger pore fouling suspected).",
                  data: { backpressure_kpa: 48.2 },
                },
              ],
            },
            {
              index: 1,
              name: "measure_kla_step",
              label: "Measure kLa",
              params: {},
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "Dynamic gassing-out step estimates synthetic kLa = 16.40 1/h.",
                  data: { kla_per_h: 16.4 },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(
      await screen.findByRole("img", {
        name: "Synthetic stirred-tank bioreactor P&ID schematic",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText("46.5%")).toBeInTheDocument();
    expect(screen.getByText("16.40 1/h")).toBeInTheDocument();
    expect(
      screen.getByText("Sparger ΔP: 48.2 kPa (ELEVATED)"),
    ).toBeInTheDocument();
  });

  it("renders extrusion bioprinter lattice Pr and UV irradiance status", async () => {
    render(
      <BenchSchematic
        run={makeRun(
          "scaffold-bioprinting-rheology-and-crosslink-check",
          [
            {
              title: "Synthetic extrusion bioprinter bench",
              rows: [
                ["UV radiometer checked", "yes"],
                ["Extrusion pressure", "75 kPa (shear-safe limit ≤ 120 kPa)"],
                ["Printhead travel speed", "8 mm/s"],
                ["Filament drop/collapse test", "completed"],
                ["Calibration lattice printed", "yes"],
                ["Pore printability Pr measured", "yes"],
                ["UV crosslink step run", "yes (360 mJ/cm² delivered)"],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "verify_uv_radiometer",
              label: "Verify UV radiometer",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "365 nm radiometer reads 10.10 mW/cm² at print bed (spec ≥ 8 mW/cm² — within nominal 9–11 mW/cm² band).",
                  data: { irradiance_mw_cm2: 10.1 },
                },
              ],
            },
            {
              index: 1,
              name: "inspect_lattice_pore_index",
              label: "Inspect Pr",
              params: {},
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "Microscopy perimeter index Pr = L²/(16A) reads 0.780 (OUT OF WINDOW (< 0.90) — rounded slumped pores).",
                  data: { pr: 0.78 },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(
      await screen.findByRole("img", {
        name: "Synthetic extrusion bioprinter & UV crosslink schematic",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText("Pore Pr = 0.780")).toBeInTheDocument();
    expect(screen.getByText("360 mJ/cm²")).toBeInTheDocument();
  });

  it("renders autonomous liquid-handler gantry, seal leak, and gravimetric strip chart", async () => {
    render(
      <BenchSchematic
        run={makeRun("autonomous-liquid-handler-calibration", [
          {
            title: "Liquid-handler bench",
            rows: [
              ["Axes homed", "yes"],
              ["Fluid path prime cycles", "3"],
              ["Test-water temperature", "21.4 °C"],
              ["Seal pressure-decay check", "5.80 kPa drop (limit ≤ 1.5 kPa)"],
              [
                "Firmware compensation",
                "scale=1.0000, backlash=0.00 µL (epoch 0)",
              ],
              ["Balance display", "98.40 mg (tared)"],
              ["Gravimetric dispenses recorded", "2"],
            ],
          },
          {
            title: "Recent gravimetric readings (up to last 10)",
            rows: [
              ["#1 (epoch 0, 100 µL)", "98.20 mg"],
              ["#2 (epoch 0, 100 µL)", "98.40 mg"],
            ],
          },
        ])}
      />,
    );
    expect(
      await screen.findByRole("img", {
        name: "Synthetic liquid-handler gantry & balance schematic",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText("Seal ΔP: 5.80 kPa (LEAK)")).toBeInTheDocument();
    expect(screen.getByText("2 recent dispense(s)")).toBeInTheDocument();
  });

  it("renders all 5 Wave 7B engineering schematics cleanly in neutral initial state with zero hidden-fault leakage", async () => {
    const cases: [string, string][] = [
      [
        "hplc-van-deemter-and-column-triage",
        "Synthetic RP-HPLC column & UV chromatogram schematic",
      ],
      [
        "ddpcr-vector-titer-and-contamination-triage",
        "Synthetic ddPCR droplet cluster & QC schematic",
      ],
      [
        "tensile-and-rosette-strain-gauge-triage",
        "Synthetic tensile dogbone, 0°/45°/90° rosette & Mohr circle schematic",
      ],
      [
        "thermal-hydraulics-loop-and-dnb-margin-triage",
        "Synthetic thermal-hydraulics test loop & DNBR margin schematic",
      ],
      [
        "embedded-pid-and-adc-aliasing-triage",
        "Synthetic embedded PID control loop & step-response schematic",
      ],
    ];
    for (const [protocolId, heading] of cases) {
      const { unmount } = render(
        <BenchSchematic run={makeRun(protocolId, [])} />,
      );
      expect(
        await screen.findByRole("img", { name: heading }),
      ).toBeInTheDocument();
      expect(
        screen.queryByText(/ALERT|LEAK|SWAP|CARRYOVER|RUNAWAY/),
      ).toBeNull();
      unmount();
    }
  });

  it("renders Wave 7B HPLC stray-light ceiling, ddPCR carryover, tensile swap, TH low-DNBR, and PID aliasing from visible logs", async () => {
    const hplc = render(
      <BenchSchematic
        run={makeRun(
          "hplc-van-deemter-and-column-triage",
          [
            {
              title: "Synthetic RP-HPLC bench",
              rows: [
                ["Degasser & pump purge", "completed"],
                ["Mobile-phase flow rate", "1.00 mL/min"],
                ["Pressure stability checked", "yes"],
                ["SST chromatogram injected", "yes"],
                ["2× dilution linearity check", "yes"],
                ["Van Deemter H(u) probed", "no"],
                ["Standby shutdown", "no"],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "inject_sst_standard",
              label: "Inject SST",
              params: {},
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Flattened peak top near 1.92 AU.",
                  data: {
                    rs: 2.15,
                    tf: 1.17,
                    peak_au: 1.92,
                    plates: 8500,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "run_twofold_dilution_check",
              label: "2x dilution",
              params: {},
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "Area ratio 1.56x.",
                  data: { area_ratio: 1.56 },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(await screen.findByText(/1\.56× \(SATURATED\)/)).toBeInTheDocument();
    hplc.unmount();

    const th = render(
      <BenchSchematic
        run={makeRun(
          "thermal-hydraulics-loop-and-dnb-margin-triage",
          [
            {
              title: "Synthetic thermal-hydraulics loop",
              rows: [
                ["Pre-heat flow & pressure check", "completed"],
                ["Electric test heater power", "250.0 kW"],
                ["Primary energy balance logged", "yes"],
                ["Secondary HX transfer checked", "yes"],
                ["Minimum DNBR evaluated", "yes"],
                ["Heater standby / cutback", "no"],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "evaluate_dnbr_margin",
              label: "Evaluate DNBR",
              params: {},
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "ALERT: DNBR < 1.30!",
                  data: { dnbr: 1.09 },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(
      await screen.findByText("Min DNBR: 1.09 (< 1.30 ALERT)"),
    ).toBeInTheDocument();
    th.unmount();

    const pid = render(
      <BenchSchematic
        run={makeRun(
          "embedded-pid-and-adc-aliasing-triage",
          [
            {
              title: "Synthetic embedded PID & ADC bench",
              rows: [
                ["PWM torque clamp", "25% (configured)"],
                ["Motor stage output", "ENABLED"],
                ["Open-loop sign check", "yes"],
                ["ADC noise spectrum (fs=1 kHz)", "yes"],
                ["Closed-loop step test", "yes"],
                ["Firmware & filter inspection", "no"],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "measure_adc_noise_spectrum",
              label: "Measure ADC FFT",
              params: {},
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "150 Hz phantom tone aliased from 1850 Hz!",
                  data: { rms_mv: 18.2, dominant_hz: 150, aliased: true },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(
      await screen.findByText("ADC FFT: 18.2 mVrms (150 Hz ALIAS)"),
    ).toBeInTheDocument();
    pid.unmount();
  });

  it("renders all 6 Wave 7C wet-lab & cell-culture SVG schematics from visible panels", async () => {
    const wetLabCases: [string, string, BenchRun["panels"]][] = [
      [
        "class-ii-bsc-session-with-spill",
        "Class II biological safety cabinet & airflow schematic",
        [
          {
            title: "Cabinet",
            rows: [
              ["Blower", "on for 15.0 min"],
              ["Sash", "working height"],
              ["Surfaces", "wiped"],
              ["Toweling", "none"],
              ["Arms", "outside"],
              ["Subculture", "not started"],
            ],
          },
        ],
      ],
      [
        "autoclave-waste-load-validation",
        "Autoclave waste-load validation & cold-spot schematic",
        [
          {
            title: "Validation set-up",
            rows: [
              ["Load", "2.0 kg, loosely closed in tray"],
              ["Thermocouples", "centre, top, drain"],
              ["Biological indicators", "placed at centre"],
              ["Positive control kept", "yes"],
            ],
          },
        ],
      ],
      [
        "micropipette-gravimetric-verification",
        "Gravimetric micropipette & analytical balance schematic",
        [
          {
            title: "Pipette",
            rows: [
              ["Pipette", "1000 µL"],
              ["Volume setting", "1000 µL"],
              ["Tip", "fitted, pre-wetted"],
              ["In tip", "1000 µL water"],
            ],
          },
          {
            title: "Bench",
            rows: [
              ["Balance", "997.4 mg"],
              ["Water temperature", "21.0 °C"],
              ["Readings recorded", "4"],
            ],
          },
        ],
      ],
      [
        "decimal-dilution-aerobic-plate-count",
        "Decimal serial-dilution rack & holding-time schematic",
        [
          {
            title: "Clock",
            rows: [["Minutes since the original dilution", "6.0"]],
          },
          {
            title: "Bottles",
            rows: [
              ["H", "mixed"],
              ["B1", "mixed"],
              ["B2", "mixed; plated 2×"],
            ],
          },
        ],
      ],
      [
        "hemocytometer-cell-count-viability",
        "Hemocytometer preparation & Neubauer chamber schematic",
        [
          {
            title: "Preparation",
            rows: [
              ["Sample", "suspension"],
              ["Suspension mixed", "yes"],
              ["Dilution", "1:2 in trypan blue"],
              ["Coverslip", "seated"],
              ["Chambers loaded", "A, B"],
            ],
          },
        ],
      ],
      [
        "maintain-an-hpsc-culture-without-spontaneous-differentiation",
        "Synthetic hPSC intake, quarantine & maintenance pipeline schematic",
        [
          {
            title: "Intake and permissions",
            rows: [
              ["Material", "hPSC vial"],
              ["Quarantine", "released"],
              ["Consent/transfer review", "recorded"],
              ["Intake QC", "4/4 cleared"],
            ],
          },
        ],
      ],
    ];
    for (const [protocolId, heading, panels] of wetLabCases) {
      const { unmount } = render(
        <BenchSchematic run={makeRun(protocolId, panels)} />,
      );
      expect(
        await screen.findByRole("img", { name: heading }),
      ).toBeInTheDocument();
      unmount();
    }
  });

  it("renders all 6 Wave 8B wet-lab culture, media & response schematics cleanly from visible panels without leaking hidden state", async () => {
    const wave8Cases: [string, string, BenchRun["panels"]][] = [
      [
        "aseptic-medium-change-with-hidden-contamination",
        "Aseptic medium change & clean-to-dirty BSC schematic",
        [
          {
            title: "Cabinet",
            rows: [
              ["Critical zone", "ISO 5 (Class 100)"],
              ["Interior", "70% ethanol"],
              ["UV lamp", "not used"],
            ],
          },
          {
            title: "Inside the cabinet",
            rows: [
              ["Target flask", "work center"],
              ["Fresh medium bottle A", "clean side"],
            ],
          },
          {
            title: "Culture",
            rows: [["Target flask", "clear at this point"]],
          },
        ],
      ],
      [
        "diagnose-a-contaminated-culture-from-clues",
        "Five-flask contamination, mycoplasma & STR triage schematic",
        [
          {
            title: "Synthetic closed-flask observations",
            rows: [
              ["Flask P", "closed; inspection pending"],
              ["Flask Q", "closed; inspection pending"],
              ["Flask R", "closed; inspection pending"],
              ["Flask S", "closed; inspection pending"],
              ["Flask T", "closed; inspection pending"],
            ],
          },
          {
            title: "Containment and dispositions",
            rows: [
              ["Flask P", "quarantined; disposition: pending; source: pending"],
              [
                "Flask Q",
                "not quarantined; disposition: pending; source: pending",
              ],
            ],
          },
        ],
      ],
      [
        "exposure-incident-first-response",
        "BSL-2 exposure first-response sequence schematic",
        [
          {
            title: "Response so far",
            rows: [
              ["Clock since incident", "4.0 min"],
              ["Washed", "yes"],
              ["Eye flushed", "no"],
              ["Material secured", "yes"],
              ["Supervisor told", "yes"],
              ["Occupational health", "no"],
              ["Route documented", "no"],
              ["Source identified", "no"],
              ["Incident record", "no"],
            ],
          },
        ],
      ],
      [
        "filter-sterilize-and-qc-a-supplemented-medium",
        "Supplemented medium filtration, inventory & QC schematic",
        [
          {
            title: "Supply review",
            rows: [["Labels and storage histories", "not inspected"]],
          },
          {
            title: "Composition",
            rows: [
              ["Basal medium", "450 mL"],
              ["Serum", "50 mL (10% final)"],
              ["Glutamine", "5 mL stock; 2 mM final"],
              ["Final volume", "505 mL"],
            ],
          },
          {
            title: "Pre-filtration QC",
            rows: [
              ["pH", "7.320"],
              ["Osmolality", "295.000 mOsm/kg"],
            ],
          },
          {
            title: "Filtration",
            rows: [
              ["Selected filter", "0.22 µm PES; lot FIL-01"],
              ["Integrity", "bubble-point pass"],
              ["Receiver", "Labelled receiver B"],
              ["Recovered", "495 mL"],
            ],
          },
        ],
      ],
      [
        "freeze-and-thaw-with-viability-outcomes",
        "Cryopreservation thermal workflow, recovery & bank schematic",
        [
          {
            title: "Synthetic harvest",
            rows: [
              ["Displayed pre-freeze viability", "95.0%"],
              ["Harvest/count recorded", "yes"],
            ],
          },
          {
            title: "Cooling and storage",
            rows: [
              ["Cooling", "controlled-rate; 1 °C/min"],
              ["Initial hold", "-80 °C for 24 h"],
              ["Nitrogen phase", "vapor"],
            ],
          },
          {
            title: "Bank location",
            rows: [
              ["Address", "D1 / R2 / B3 / A4"],
              ["Tier", "working"],
            ],
          },
        ],
      ],
      [
        "passage-an-adherent-line-to-a-target-density",
        "Adherent passage, viable count & target-density schematic",
        [
          {
            title: "Culture",
            rows: [
              ["Displayed confluence", "80%"],
              ["Entered confluence", "80%"],
              ["Disposition", "passage"],
            ],
          },
          {
            title: "Harvest",
            rows: [
              ["Wash", "DPBS without Ca/Mg; 5 mL"],
              ["Detachment", "95% displayed; 95% entered"],
            ],
          },
          {
            title: "Synthetic counting panel",
            rows: [
              ["Dilution", "1:2"],
              ["Recorded viable concentration", "1.2e+06 cells/mL"],
              ["Recorded viability", "96%"],
            ],
          },
        ],
      ],
    ];
    for (const [protocolId, heading, panels] of wave8Cases) {
      const { unmount } = render(
        <BenchSchematic run={makeRun(protocolId, panels)} />,
      );
      expect(
        await screen.findByRole("img", { name: heading }),
      ).toBeInTheDocument();
      unmount();
    }
  });

  it("renders all 5 Wave 9B engineering & bioanalytical schematics cleanly in neutral state with zero leakage and live fault alerts", async () => {
    const wave9Neutral: [string, string][] = [
      [
        "dls-nanoparticle-sizing-and-dlvo-triage",
        "Synthetic DLS backscatter & DLVO stability schematic",
      ],
      [
        "elisa-standard-curve-and-hook-effect-triage",
        "Synthetic sandwich ELISA 96-well plate & 4PL curve schematic",
      ],
      [
        "concrete-cylinder-compression-and-rebar-qa-triage",
        "Synthetic concrete compression press & mock slab NDT schematic",
      ],
      [
        "microgrid-inverter-sync-and-relay-triage",
        "Synthetic two-inverter AC microgrid sync & 87B relay schematic",
      ],
      [
        "enzyme-kinetics-and-uv-vis-unknown-triage",
        "Synthetic UV-Vis 340 nm enzyme kinetics & linearity schematic",
      ],
    ];
    for (const [protocolId, heading] of wave9Neutral) {
      const { unmount } = render(
        <BenchSchematic run={makeRun(protocolId, [])} />,
      );
      expect(
        await screen.findByRole("img", { name: heading }),
      ).toBeInTheDocument();
      expect(
        screen.queryByText(
          /HOOK JUMP|DLVO COLLAPSE|INVERTED|HONEYCOMB|STRAY LIGHT/,
        ),
      ).toBeNull();
      unmount();
    }

    const dlsFault = render(
      <BenchSchematic
        run={makeRun(
          "dls-nanoparticle-sizing-and-dlvo-triage",
          [
            {
              title: "Synthetic DLS & zeta bench",
              rows: [
                ["Cuvette temperature (Peltier)", "25.0 °C (equilibrated)"],
                [
                  "Cuvette & solvent table",
                  "verified (n=1.333, η=0.890 mPa·s)",
                ],
                [
                  "Primary DLS cumulants",
                  "Z-avg 56.4 nm, PDI 0.13, atten 1.8%, β 0.71",
                ],
                [
                  "10× dilution diagnostic",
                  "Z-avg 82.1 nm, PDI 0.08, atten 28.0% (recovered)",
                ],
                ["Optical bench standby", "engaged (shutter closed)"],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "measure_dls_cumulants",
              label: "Measure DLS cumulants",
              params: {},
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Depressed intercept multiple scattering.",
                  data: {
                    z_avg_nm: 56.4,
                    pdi: 0.13,
                    attenuator_pct: 1.8,
                    g2_intercept: 0.71,
                    decay_profile: "depressed-intercept-multiple-scattering",
                  },
                },
              ],
            },
            {
              index: 1,
              name: "run_tenfold_dilution_check",
              label: "10x dilution",
              params: {},
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "Dilution relieved multiple scattering.",
                  data: {
                    diluted_z_avg_nm: 82.1,
                    diluted_attenuator_pct: 28.0,
                    multiple_scattering_relieved: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(await screen.findByText(/TURBID RECOVERED/)).toBeInTheDocument();
    dlsFault.unmount();

    const gridFault = render(
      <BenchSchematic
        run={makeRun(
          "microgrid-inverter-sync-and-relay-triage",
          [
            {
              title: "Synthetic microgrid tie & relay bench",
              rows: [
                [
                  "LOTO & relay settings (25 / 87B)",
                  "VERIFIED (LOTO clear; 25 sync ≤ 10°; 87B pickup 0.25 pu)",
                ],
                [
                  "Synchroscope phase angle (Relay 25)",
                  "Δθ = 38.4° (OUT OF SYNC — exceeds ≤ 10° close limit!)",
                ],
                ["Bus-tie breaker 52-T status", "OPEN (pre-sync standby)"],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "measure_synchroscope_phase_angle",
              label: "Measure synchroscope",
              params: {},
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Out of sync.",
                  data: { delta_theta_deg: 38.4, in_sync: false },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(
      await screen.findByText("Relay 25: Δθ 38.4° (OUT OF SYNC)"),
    ).toBeInTheDocument();
    gridFault.unmount();
  });

  it("renders all 5 Wave 10A core-science, math & audit schematics cleanly in neutral and active states with zero leakage", async () => {
    const wave10Neutral: [string, string][] = [
      [
        "afm-indentation-and-cell-traction-triage",
        "Synthetic AFM nanoindentation & cell-traction schematic",
      ],
      [
        "bomb-calorimetry-and-gas-kinetics-triage",
        "Synthetic isoperibol calorimeter & ideal-gas closure schematic",
      ],
      [
        "pendulum-gyro-and-forced-oscillator-triage",
        "Synthetic forced damped oscillator & Bode sweep schematic",
      ],
      [
        "numerical-ode-stability-and-conditioning-triage",
        "Synthetic numerical conditioning, ODE stability & flux closure schematic",
      ],
      [
        "experimental-design-and-governance-audit-triage",
        "Synthetic experimental design, power & governance audit schematic",
      ],
    ];
    for (const [protocolId, heading] of wave10Neutral) {
      const { unmount } = render(
        <BenchSchematic run={makeRun(protocolId, [])} />,
      );
      expect(
        await screen.findByRole("img", { name: heading }),
      ).toBeInTheDocument();
      expect(
        screen.queryByText(
          /MISMATCH|BOTTOMING|ADHESION|HEAT LEAK|ZERO DRIFT|IGNITION OFFSET|TILT BIAS|EDDY DRAG|SOFTENING|ILL-CONDITIONED|BLOWUP|INVERTED|PSEUDOREPLICATED|CONFOUNDED|FDR LEAK|UNDERPOWERED/,
        ),
      ).toBeNull();
      unmount();
    }

    // 1. AFM thin-gel bottoming + clamped TFM + parked head
    const afm = render(
      <BenchSchematic
        run={makeRun(
          "afm-indentation-and-cell-traction-triage",
          [
            {
              title: "Synthetic AFM & cell-traction bench",
              rows: [
                [
                  "Optical lever & thermal tune",
                  "k_c 0.045 N/m, f0 11.4 kHz, SUM 4.20 V",
                ],
                [
                  "Hard-glass InvOLS check",
                  "42.2 nm/V (1.00× preset; verified)",
                ],
                [
                  "Baseline Hertz indentation",
                  "E_app 6.45 kPa at 600 nm (F 2.65 nN, R² 0.962)",
                ],
                [
                  "Cell traction (TFM beads)",
                  "T_rms 245 Pa, u_rms 0.23 µm (clamped beads)",
                ],
                [
                  "Depth probe (200 vs 1200 nm)",
                  "E200 4.78 → E1200 7.45 kPa (1.56×, h 3.5 µm, δ/h 0.34)",
                ],
                [
                  "Z-piezo head & SLD laser",
                  "parked (+120 µm clearance, SLD standby)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "run_depth_dependence_probe",
              label: "Depth probe",
              params: {},
              clock_minutes: 8,
              events: [
                {
                  kind: "readout",
                  text: "Strong depth stiffening.",
                  data: {
                    e_app_200_kpa: 4.78,
                    e_app_1200_kpa: 7.45,
                    stiffening_ratio: 1.56,
                    measured_gel_thickness_um: 3.5,
                    delta_over_h_1200: 0.34,
                    bottoming_detected: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(
      await screen.findByText("Depth 200→1200: 1.56× · δ/h 0.34 (BOTTOMING)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText(/TFM: u_rms 0\.23 µm.*\(CLAMPED\)/),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Z-Piezo: parked (+120 µm, SLD standby)"),
    ).toBeInTheDocument();
    afm.unmount();

    // 2. Calorimetry jacket heat leak + vented standby
    const cal = render(
      <BenchSchematic
        run={makeRun(
          "bomb-calorimetry-and-gas-kinetics-triage",
          [
            {
              title: "Synthetic isoperibol calorimeter & gas-law bench",
              rows: [
                [
                  "Vessel seal & ambient zero",
                  "seal intact; vented P_zero = +0.08 kPa (within ±0.5 kPa)",
                ],
                [
                  "Isoperibol jacket & pre-period",
                  "25.00 °C (equilibrated; r1 = +0.01080 K/min)",
                ],
                [
                  "Calorimetry thermal pulse",
                  "ΔT_obs 2.4120 K, raw |Δu| 24.310 kJ/g (-8.03%)",
                ],
                [
                  "Regnault–Pfaundler drift",
                  "k_leak 0.01240 min⁻¹, δT_RP +0.2140 K, |Δu|_RP 26.440 kJ/g (+0.02%) [HIGH LEAK]",
                ],
                ["Vessel pressure & standby", "ambient vented (safe standby)"],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "evaluate_regnault_pfaundler_drift",
              label: "RP drift",
              params: {},
              clock_minutes: 22,
              events: [
                {
                  kind: "readout",
                  text: "Elevated jacket cooling constant.",
                  data: {
                    r1_k_per_min: 0.0108,
                    r2_k_per_min: -0.0195,
                    k_leak_per_min: 0.0124,
                    delta_t_obs_k: 2.412,
                    delta_t_rp_k: 0.214,
                    delta_u_rp_kj_per_g: 26.44,
                    rp_thermal_error_pct: 0.02,
                    elevated_heat_leak: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(
      await screen.findByText(/RP Drift: k_leak 0\.0124.*\(HEAT LEAK\)/),
    ).toBeInTheDocument();
    expect(screen.getByText("Vessel: vented safe standby")).toBeInTheDocument();
    cal.unmount();

    // 3. Forced oscillator with live Bode curve_samples + nonlinear softening
    const osc = render(
      <BenchSchematic
        run={makeRun(
          "pendulum-gyro-and-forced-oscillator-triage",
          [
            {
              title: "Synthetic forced oscillator & DAQ bench",
              rows: [
                ["Transport lock pin", "removed (rotor free)"],
                [
                  "Static sensor zero-offset",
                  "a_DC +0.01 m/s² (tilt +0.1° — within ±0.5°)",
                ],
                ["Harmonic drive motor", "standby (disarmed & verified)"],
                [
                  "Frequency sweep (amplitude & phase)",
                  "f_peak 2.38 Hz, θ_enc 42.4°, θ_acc 42.4°, φ(f0) -148.2°, Q_bw 8.1",
                ],
                [
                  "Amplitude-linearity check",
                  "probe 5.8° @ 2.50 Hz vs cfg 42.4° @ 2.38 Hz (Δf -0.12 Hz, acc/enc 1.000)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "run_frequency_sweep",
              label: "Frequency sweep",
              params: { start_freq_hz: 1.8, end_freq_hz: 3.2 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "Softening sweep.",
                  data: {
                    peak_freq_hz: 2.38,
                    peak_amp_enc_deg: 42.4,
                    peak_amp_acc_deg: 42.4,
                    acc_to_enc_ratio: 1.0,
                    phase_at_f0_deg: -148.2,
                    q_from_bandwidth: 8.1,
                    large_angle_flagged: true,
                    sweep_bracketed_resonance: true,
                    curve_samples: [
                      {
                        f_hz: 1.8,
                        amp_enc_deg: 7.4,
                        amp_acc_deg: 7.4,
                        phase_deg: -9.5,
                      },
                      {
                        f_hz: 2.38,
                        amp_enc_deg: 42.4,
                        amp_acc_deg: 42.4,
                        phase_deg: -92.0,
                      },
                      {
                        f_hz: 2.5,
                        amp_enc_deg: 18.2,
                        amp_acc_deg: 18.2,
                        phase_deg: -148.2,
                      },
                      {
                        f_hz: 3.2,
                        amp_enc_deg: 5.5,
                        amp_acc_deg: 5.5,
                        phase_deg: -172.0,
                      },
                    ],
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(
      await screen.findByText(/Bode: f_pk 2\.38 Hz.*\(SOFTENING\)/),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Bode Amplitude & Phase Sweep"),
    ).toBeInTheDocument();
    osc.unmount();

    // 4. Numerical solver ODE blowup + inverted face + archive lock
    const num = render(
      <BenchSchematic
        run={makeRun(
          "numerical-ode-stability-and-conditioning-triage",
          [
            {
              title: "Synthetic numerical solver verification bench",
              rows: [
                [
                  "Benchmark contract",
                  "loaded (κ₂ ≤ 1000, drift ≤ 1e-04, flux ≤ 1e-04)",
                ],
                [
                  "Linear residual & SVD (Ax = b)",
                  "||r||₂ 1.50e-11, κ₂ 18.4, min/max pivot 0.34 (well-conditioned)",
                ],
                [
                  "ODE step-halving (h, h/2, h/4)",
                  "Forward Euler h=0.05 s: G=-1.50 (BLOWUP max|y_f|=58.2); h/2=0.025 s stabilized",
                ],
                [
                  "Gauss flux closure (∂Ω vs Ω)",
                  "Φ_surf +2.1000 vs Φ_vol +4.5000 (ΔΦ -2.4000, rel err 5.33e-01 — MISMATCH)",
                ],
                [
                  "Boundary face-normal audit",
                  "5/6 outward, face +x INVERTED (-1; ΔΦ = 2×|Φ_+x|, fixed rel err 1.20e-16)",
                ],
                ["Verification archive", "locked (5 probes archived)"],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "run_ode_step_halving_check",
              label: "ODE step-halving",
              params: {},
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "Stiffness blowup.",
                  data: {
                    pipeline_scheme: "forward-euler",
                    base_step_s: 0.05,
                    amplification_factors: [-1.5, -0.25, 0.375],
                    abs_amplification_base: 1.5,
                    stiffness_blowup: true,
                    rk4_ref_abs_amp: 0.61,
                    backward_euler_ref_amp: 0.286,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "audit_boundary_face_normals",
              label: "Audit normals",
              params: {},
              clock_minutes: 6,
              events: [
                {
                  kind: "readout",
                  text: "Inverted +x.",
                  data: {
                    face_orientations: {
                      "+x": -1,
                      "-x": 1,
                      "+y": 1,
                      "-y": 1,
                      "+z": 1,
                      "-z": 1,
                    },
                    inverted_faces: ["+x"],
                    all_normals_outward: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(
      await screen.findByText(/ODE: FE \|G\|=1\.50 \(STIFFNESS BLOWUP\)/),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Gauss flux: face +x INVERTED (-1 normal)"),
    ).toBeInTheDocument();
    expect(screen.getByText("Archive: LOCKED (5 probes)")).toBeInTheDocument();
    num.unmount();

    // 5. Experimental audit pseudoreplication + batch confounding + BH-FDR leak + sealed dossier
    const audit = render(
      <BenchSchematic
        run={makeRun(
          "experimental-design-and-governance-audit-triage",
          [
            {
              title: "Synthetic experimental design & governance audit bench",
              rows: [
                [
                  "Preregistration & governance gate",
                  "verified (STUDY-SYN-402 locked; primary SA-BM-01; non-clinical synthetic)",
                ],
                [
                  "Replicate hierarchy (N_bio vs n_tech)",
                  "COLLAPSED: claimed n = 72/arm → N_bio = 6 × 12 wells (SE shrunk 3.46×; FAIL)",
                ],
                [
                  "Batch-by-arm randomization & blinding",
                  "CONFOUNDED (85% Trt A / 85% Ctrl B; V = 0.70; Tech 1 UNBLINDED; FAIL)",
                ],
                [
                  "Multiplicity & BH-FDR (20 biomarkers)",
                  "FDR LEAK: primary p = 0.41 (null); BM-14 raw p = 0.028 → q_BH = 0.56 (0/20 q ≤ 0.05; FAIL)",
                ],
                [
                  "Biological-N power & 95% CI",
                  "UNDERPOWERED: N_bio = 6/arm power 35.1% (claimed 99.9%), CI [-0.52, +1.84]",
                ],
                [
                  "Audit dossier seal & digest",
                  "SEALED (4/4 probes; digest a1b2c3d4e5f6)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "audit_batch_randomization",
              label: "Audit batch",
              params: {},
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "Batch confounded.",
                  data: {
                    treated_batch_a: 17,
                    treated_batch_b: 3,
                    control_batch_a: 3,
                    control_batch_b: 17,
                    treated_batch_a_pct: 85.0,
                    control_batch_b_pct: 85.0,
                    cramers_v: 0.7,
                    blinding_intact: false,
                    batch_balance_pass: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(
      await screen.findByText(/Hierarchy: N_bio=6 × 12.*\(PSEUDOREPLICATED\)/),
    ).toBeInTheDocument();
    expect(
      screen.getByText(/Batch: 85% Trt A.*\(CONFOUNDED\)/),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Multiplicity: BM-14 q_BH=0.56 · 0/20 (FDR LEAK)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Power: 35.1% (UNDERPOWERED) · SEALED (4/4)"),
    ).toBeInTheDocument();
    audit.unmount();
  });

  it("renders gamma-spectroscopy MCA schematic cleanly in neutral and active fault states using theme CSS variables", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("gamma-spectroscopy-mca-deadtime-triage", [
          {
            title: "Synthetic gamma MCA bench",
            rows: [
              ["HV bias & interlock", "OFF (0 V) — interlock not verified"],
              ["Paired blank background", "not acquired"],
              ["Dual-line energy calibration", "not run"],
              ["Sample MCA acquisition", "not acquired"],
              ["Dead-time & pileup check", "not checked"],
              ["Currie Lc / Ld & MDA", "not computed"],
            ],
          },
        ])}
      />,
    );
    expect(
      await screen.findByRole("img", {
        name: "Synthetic gamma MCA spectrum, dead-time & Currie MDA schematic",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText("HV: 0 V (Unverified)")).toBeInTheDocument();
    expect(screen.queryByText(/DRIFT|OVERLOAD|FAIL/)).toBeNull();
    neutral.unmount();

    const sampleBins = Array.from({ length: 64 }, (_, i) => {
      const ch = (i + 0.5) * 25;
      const peak = Math.round(900 * Math.exp(-0.5 * ((ch - 585) / 24) ** 2));
      return 40 + peak;
    });
    const active = render(
      <BenchSchematic
        run={makeRun(
          "gamma-spectroscopy-mca-deadtime-triage",
          [
            {
              title: "Synthetic gamma MCA bench",
              rows: [
                ["HV bias & interlock", "ENABLED (900 V) — interlock PASS"],
                [
                  "Paired blank background",
                  "7.85 cps in ROI (N_b=2355 in 300 s) [ELEVATED]",
                ],
                [
                  "Dual-line energy calibration",
                  "662→ch 585.6 (-76.4 keV), 1332→ch 1178.2, slope 1.131 keV/ch (DRIFT ALERT)",
                ],
                [
                  "Sample MCA acquisition",
                  "10 cm, 2 µs, LT 300 s (RT 510.2 s), peak ch 585.4, gross ROI 2410",
                ],
                [
                  "Dead-time & pileup check",
                  "DT 41.2% (LT 58.8%), pileup 12.6% (OVERLOAD ALERT)",
                ],
                [
                  "Currie Lc / Ld & MDA",
                  "net 0.18 cps, Lc 113.0, Ld 228.7, MDA 5.98 Bq (FAIL / < MDA)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "run_check_source_energy_cal",
              label: "Run dual-line energy calibration",
              params: {},
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Drift detected.",
                  data: {
                    spectrum_kind: "check-source",
                    ch_662: 585.6,
                    ch_1332: 1178.2,
                    offset_662_kev: -76.4,
                    cal_pass: false,
                    spectrum_bins: sampleBins,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "measure_sample_spectrum",
              label: "Acquire sample MCA spectrum",
              params: {
                distance_cm: 10,
                shaping_time_us: "2.0",
                live_time_s: 300,
              },
              clock_minutes: 8,
              events: [
                {
                  kind: "readout",
                  text: "Sample spectrum acquired.",
                  data: {
                    spectrum_kind: "sample",
                    peak_channel: 585.4,
                    deadtime_pct: 41.2,
                    livetime_pct: 58.8,
                    pileup_ratio_pct: 12.6,
                    spectrum_bins: sampleBins,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "check_deadtime_and_pileup_ratio",
              label: "Audit dead-time & pileup",
              params: {},
              clock_minutes: 8.5,
              events: [
                {
                  kind: "readout",
                  text: "Dead-time overload.",
                  data: {
                    deadtime_pct: 41.2,
                    livetime_pct: 58.8,
                    pileup_ratio_pct: 12.6,
                    deadtime_pass: false,
                    pileup_pass: false,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "compute_currie_mda_and_net_counts",
              label: "Compute Currie MDA",
              params: {},
              clock_minutes: 9,
              events: [
                {
                  kind: "readout",
                  text: "Currie MDA fail.",
                  data: {
                    net_roi_cps: 0.18,
                    lc_counts: 113.0,
                    ld_counts: 228.7,
                    mda_bq: 5.98,
                    mda_pass: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );

    const svg = await screen.findByRole("img", {
      name: "Synthetic gamma MCA spectrum, dead-time & Currie MDA schematic",
    });
    expect(
      screen.getByText("HV: 900 V ON (Interlock PASS)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Energy cal: DRIFT (-76.4 keV)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Dead-time: 41.2% · Pileup: 12.6% (OVERLOAD)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Currie MDA: 5.98 Bq (FAIL / < MDA)"),
    ).toBeInTheDocument();
    expect(screen.getByText("FAIL (< MDA)")).toBeInTheDocument();
    // Theme-aware backdrop uses CSS variable var(--graph-bg) rather than hardcoded white
    const themeRect = svg.querySelector('rect[fill="var(--graph-bg)"]');
    expect(themeRect).not.toBeNull();
    expect(svg.querySelector('rect[fill="#ffffff"]')).toBeNull();
    active.unmount();
  });

  it("renders fluorescence microscope schematic cleanly in neutral and active fault states with CSS tokens and a11y", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("fluorescence-microscope-alignment-and-snr-triage", [
          {
            title: "Synthetic fluorescence microscope bench",
            rows: [
              [
                "Optical safety & shutter",
                "NOT VERIFIED (enclosure interlock & shutter pending)",
              ],
              ["Köhler field diaphragm", "not aligned"],
              ["60×/1.40 NA immersion oil", "not inspected"],
              ["Filter cube & channels", "not verified"],
              ["Exposure/gain linearity sweep", "not run"],
              ["100 nm bead PSF FWHM & SNR", "not measured"],
            ],
          },
        ])}
      />,
    );
    const neutralSvg = await screen.findByRole("img", {
      name: "Synthetic fluorescence microscope optical train, histogram & PSF schematic",
    });
    expect(neutralSvg).toHaveAttribute("aria-labelledby");
    expect(neutralSvg.querySelector("title")).not.toBeNull();
    expect(neutralSvg.querySelector("desc")).not.toBeNull();
    expect(
      screen.getByRole("list", { name: "Schematic status indicators" }),
    ).toBeInTheDocument();
    expect(screen.getByText("Shutter: Unverified")).toBeInTheDocument();
    expect(
      screen.queryByText(/MISALIGNED|BUBBLE|BLEEDTHROUGH|CLIPPED|BROADENED/),
    ).toBeNull();
    neutral.unmount();

    const histBins = Array.from({ length: 32 }, (_, idx) =>
      idx === 31 ? 4200 : idx < 4 ? 1800 : 120 + idx * 15,
    );
    const active = render(
      <BenchSchematic
        run={makeRun(
          "fluorescence-microscope-alignment-and-snr-triage",
          [
            {
              title: "Synthetic fluorescence microscope bench",
              rows: [
                [
                  "Optical safety & shutter",
                  "VERIFIED (enclosure closed, sCMOS -10 °C, non-operational sim)",
                ],
                [
                  "Köhler field diaphragm",
                  "decenter 1.4%, field CV 3.2%, condenser defocus 0.05 mm (PASS)",
                ],
                [
                  "60×/1.40 NA immersion oil",
                  "BUBBLE DETECTED (1.12 mm, eff NA 0.82)",
                ],
                [
                  "Filter cube & channels",
                  "GFP→RFP crosstalk 28.4%, blank floor 17200 ADU (BLEEDTHROUGH ALERT)",
                ],
                [
                  "Exposure/gain linearity sweep",
                  "100 ms @ 25% (low-hdr), peak 65535 ADU, clipped 18.4%, 2× ratio 1.24×, SNR 5.6, bleach 4.2% (CLIPPED, bleach OK)",
                ],
                [
                  "100 nm bead PSF FWHM & SNR",
                  "FWHM 448.2 nm (asym 1.38), SNR 5.6, contrast 1.5× (PSF / SNR ALERT)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "inspect_objective_immersion_oil",
              label: "Inspect immersion oil",
              params: {},
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Air bubble detected.",
                  data: {
                    bubble_present: true,
                    bubble_diameter_mm: 1.12,
                    effective_na: 0.82,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "verify_filter_cube_channels",
              label: "Verify filter cube",
              params: {},
              clock_minutes: 3.5,
              events: [
                {
                  kind: "readout",
                  text: "Bleedthrough alert.",
                  data: {
                    bleedthrough_pct: 28.4,
                    blank_floor_adu: 17200,
                    cube_pass: false,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "run_exposure_gain_sweep",
              label: "Run exposure sweep",
              params: {
                exposure_ms: 100,
                excitation_pct: 25,
                camera_gain: "low-hdr",
              },
              clock_minutes: 5.5,
              events: [
                {
                  kind: "readout",
                  text: "Detector saturation clip.",
                  data: {
                    peak_adu: 65535,
                    clipped_pixels_pct: 18.4,
                    linearity_ratio: 1.24,
                    snr: 5.6,
                    bleaching_loss_pct: 4.2,
                    clipped_alert: true,
                    bleaching_alert: false,
                    intensity_bins: histBins,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "measure_bead_psf_fwhm",
              label: "Measure bead PSF",
              params: {},
              clock_minutes: 7.5,
              events: [
                {
                  kind: "readout",
                  text: "Broadened PSF.",
                  data: {
                    psf_fwhm_nm: 448.2,
                    bead_snr: 5.6,
                    bead_peak_adu: 65535,
                    bead_clipped: true,
                    psf_pass: false,
                    intensity_bins: histBins,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );

    const svg = await screen.findByRole("img", {
      name: "Synthetic fluorescence microscope optical train, histogram & PSF schematic",
    });
    expect(
      screen.getByText("Shutter: OPEN (Interlock PASS)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Immersion oil: AIR BUBBLE (NA 0.82)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Filter cube: BLEEDTHROUGH (28.4%)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("PSF: 448.2 nm · SNR 5.6 (ALERT)"),
    ).toBeInTheDocument();
    expect(screen.getByText("448.2 nm")).toBeInTheDocument();
    expect(screen.getByText("SNR 5.6")).toBeInTheDocument();
    expect(svg.querySelector('rect[fill="var(--graph-bg)"]')).not.toBeNull();
    expect(svg.querySelector('rect[fill="#ffffff"]')).toBeNull();
    active.unmount();
  });

  it("renders microfluidic droplet schematic cleanly in neutral and active fault states with CSS tokens and a11y", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("microfluidic-droplet-chip-and-bubble-triage", [
          {
            title: "Synthetic microfluidic droplet bench",
            rows: [
              [
                "Chip & fluidic boundary",
                "NOT INSPECTED (bond, waste catch & zero check pending)",
              ],
              ["Degassed-buffer priming", "not primed"],
              ["Outlet back-pressure", "not stabilized"],
              ["Flow-ratio & Ca sweep", "not swept"],
              ["Inline bubble-trap purge", "not purged"],
              ["Droplet diameter & CV%", "not inspected"],
            ],
          },
        ])}
      />,
    );
    const neutralSvg = await screen.findByRole("img", {
      name: "Synthetic microfluidic flow-focusing junction, ΔP gauge & droplet CV schematic",
    });
    expect(neutralSvg).toHaveAttribute("aria-labelledby");
    expect(neutralSvg.querySelector("title")).not.toBeNull();
    expect(neutralSvg.querySelector("desc")).not.toBeNull();
    expect(
      screen.getByRole("list", { name: "Schematic status indicators" }),
    ).toBeInTheDocument();
    expect(screen.getByText("Boundary: Uninspected")).toBeInTheDocument();
    expect(
      screen.queryByText(/OCCLUSION|PULSATION|INVERTED|Debris!|Gas slug!/),
    ).toBeNull();
    neutral.unmount();

    const active = render(
      <BenchSchematic
        run={makeRun(
          "microfluidic-droplet-chip-and-bubble-triage",
          [
            {
              title: "Synthetic microfluidic droplet bench",
              rows: [
                [
                  "Chip & fluidic boundary",
                  "DEPRESSURIZED & PARKED SAFE (0 µL/min, 0 kPa vented)",
                ],
                [
                  "Outlet back-pressure",
                  "outlet 15 kPa, inlet ΔP 88.4 kPa, ripple 0.85 kPa (OCCLUSION / HIGH ΔP)",
                ],
                [
                  "Flow-ratio & Ca sweep",
                  "Qc=10 / Qd=3 µL/min (ratio 3.33, Ca 0.0240, ΔP 88.4 kPa, θ_wall 58°, Ca WINDOW PASS)",
                ],
                [
                  "Inline bubble-trap purge",
                  "0.0 nL gas vented (ΔP unchanged at 88.4 kPa, ripple 0.85 kPa)",
                ],
                [
                  "Droplet diameter & CV%",
                  "mean 68.5 µm, CV 16.2%, sphericity 0.63, 120 Hz (CV / MORPHOLOGY ALERT)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "sweep_flow_ratio_capillary",
              label: "Sweep flow ratio",
              params: { q_continuous_ul_min: 10, q_dispersed_ul_min: 3 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "High ΔP and wall pinning.",
                  data: {
                    capillary_number: 0.024,
                    delta_p_kpa: 88.4,
                    ripple_kpa: 0.85,
                    ripple_hz: 0,
                    contact_angle_deg: 58,
                    wetting_alert: true,
                    overpressure_alert: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "inspect_droplet_cv",
              label: "Inspect droplet CV",
              params: {},
              clock_minutes: 6,
              events: [
                {
                  kind: "readout",
                  text: "Polydisperse droplets.",
                  data: {
                    mean_diameter_um: 68.5,
                    droplet_cv_pct: 16.2,
                    sphericity: 0.63,
                    generation_hz: 120,
                    delta_p_kpa: 88.4,
                    ripple_kpa: 0.85,
                    ripple_hz: 0,
                    contact_angle_deg: 58,
                    cv_pass: false,
                    droplet_diameters_um: [
                      54, 72, 64, 81, 58, 76, 62, 79, 55, 74, 66, 80,
                    ],
                  },
                },
              ],
            },
          ],
        )}
      />,
    );

    const svg = await screen.findByRole("img", {
      name: "Synthetic microfluidic flow-focusing junction, ΔP gauge & droplet CV schematic",
    });
    expect(
      screen.getByText("Manifold: PARKED SAFE (0 kPa)"),
    ).toBeInTheDocument();
    expect(screen.getByText("ΔP: 88.4 kPa (OCCLUSION)")).toBeInTheDocument();
    expect(screen.getByText("Wetting: INVERTED (58°)")).toBeInTheDocument();
    expect(screen.getByText("Droplet CV: 16.2% (ALERT)")).toBeInTheDocument();
    expect(screen.getByText("16.2%")).toBeInTheDocument();
    expect(screen.getByText("Debris!")).toBeInTheDocument();
    expect(svg.querySelector('rect[fill="var(--graph-bg)"]')).not.toBeNull();
    expect(svg.querySelector('rect[fill="#ffffff"]')).toBeNull();
    expect(svg.querySelectorAll("ellipse")).toHaveLength(12);
    active.unmount();
  });

  it("renders lithium-cell EIS Nyquist, 4-cell balance & thermal-interlock schematic cleanly in neutral and active fault states with CSS tokens only", async () => {
    const viewsSource = readFileSync(
      resolve(
        process.cwd(),
        "src/components/benchSchematics/wave16HardwareEnergyViews.tsx",
      ),
      "utf8",
    );
    expect(viewsSource).not.toMatch(/#[0-9a-fA-F]{3,8}\b/);

    const neutral = render(
      <BenchSchematic
        run={makeRun("battery-eis-and-capacity-fade-triage", [
          {
            title: "Synthetic lithium-cell cycler & EIS bench",
            rows: [
              [
                "Enclosure thermal interlock",
                "NOT VERIFIED (enclosure thermal interlock & scope boundary pending)",
              ],
              ["4S cell OCV & balance", "not scanned"],
              ["Thermocouple continuity", "not checked"],
              ["EIS Nyquist sweep (0.1 Hz–10 kHz)", "not swept"],
              ["1C reference discharge pulse", "not run"],
              ["Capacity retention & CE audit", "not audited"],
            ],
          },
        ])}
      />,
    );
    const neutralSvg = await screen.findByRole("img", {
      name: "Synthetic lithium-cell Nyquist EIS, 4-cell balance & thermal-interlock schematic",
    });
    expect(neutralSvg).toHaveAttribute("aria-labelledby");
    expect(neutralSvg.querySelector("title")).not.toBeNull();
    expect(neutralSvg.querySelector("desc")).not.toBeNull();
    expect(
      screen.getByRole("list", { name: "Schematic status indicators" }),
    ).toBeInTheDocument();
    expect(screen.getByText("Interlock: Unverified")).toBeInTheDocument();
    expect(
      screen.queryByText(
        /OHMIC RISE|POLARIZATION|IMBALANCED|OPEN CIRCUIT|TRIP/,
      ),
    ).toBeNull();
    neutral.unmount();

    const nyquistPoints = [
      { freq_hz: 10000, z_real_mohm: 22.1, z_neg_imag_mohm: 1.1 },
      { freq_hz: 1000, z_real_mohm: 24.5, z_neg_imag_mohm: 14.2 },
      { freq_hz: 100, z_real_mohm: 62.0, z_neg_imag_mohm: 64.5 },
      { freq_hz: 10, z_real_mohm: 148.0, z_neg_imag_mohm: 42.0 },
      { freq_hz: 1, z_real_mohm: 162.5, z_neg_imag_mohm: 11.4 },
      { freq_hz: 0.1, z_real_mohm: 168.0, z_neg_imag_mohm: 9.8 },
    ];
    const active = render(
      <BenchSchematic
        run={makeRun(
          "battery-eis-and-capacity-fade-triage",
          [
            {
              title: "Synthetic lithium-cell cycler & EIS bench",
              rows: [
                [
                  "Enclosure thermal interlock",
                  "PARKED SAFE (0.0 A DC load open, standby relay latched)",
                ],
                [
                  "4S cell OCV & balance",
                  "C1 3.850 V, C2 3.848 V, C3 3.562 V, C4 3.851 V (spread 289.0 mV, IMBALANCE ALERT)",
                ],
                [
                  "Thermocouple continuity",
                  "OPEN CIRCUIT on Cell 2 (loop > 1000 Ω, INTERLOCK FAULT)",
                ],
                [
                  "EIS Nyquist sweep (0.1 Hz–10 kHz)",
                  "10.0 mV AC: R_s 22.0 mΩ, R_ct 140.5 mΩ (HIGH R_ct)",
                ],
                [
                  "1C reference discharge pulse",
                  "INTERLOCK TRIP (0.0 A delivered on 1.00C request; open TC inhibited load)",
                ],
                [
                  "Capacity retention & CE audit",
                  "retention 81.4% (limit ≥ 92%), CE 97.10% (limit ≥ 99.0%) (FADE / CE ALERT)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "scan_four_cell_ocv_balance",
              label: "Scan 4-cell OCV",
              params: {},
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Imbalance detected.",
                  data: {
                    cell_voltages_v: [3.85, 3.848, 3.562, 3.851],
                    spread_mv: 289.0,
                    balance_pass: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "check_thermocouple_continuity",
              label: "Check thermocouples",
              params: {},
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Cell 2 open.",
                  data: {
                    tc_pass: false,
                    open_channel: "Cell 2",
                  },
                },
              ],
            },
            {
              index: 2,
              name: "run_eis_sweep",
              label: "Run EIS sweep",
              params: { ac_amplitude_mv: 10 },
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "High R_ct.",
                  data: {
                    r_s_mohm: 22.0,
                    r_ct_mohm: 140.5,
                    ohmic_alert: false,
                    ct_alert: true,
                    amplitude_alert: false,
                    nyquist_points: nyquistPoints,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "run_1c_discharge_pulse",
              label: "Run 1C pulse",
              params: { c_rate: 1.0, cutoff_voltage_v: 3.0 },
              clock_minutes: 7,
              events: [
                {
                  kind: "readout",
                  text: "Interlock trip.",
                  data: {
                    interlock_tripped: true,
                    early_cutoff: false,
                    sag_alert: false,
                  },
                },
              ],
            },
            {
              index: 4,
              name: "audit_coulombic_efficiency_retention",
              label: "Audit CE",
              params: {},
              clock_minutes: 8.5,
              events: [
                {
                  kind: "readout",
                  text: "Retention fade.",
                  data: {
                    capacity_retention_pct: 81.4,
                    coulombic_eff_pct: 97.1,
                    retention_pass: false,
                    ce_pass: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );

    const svg = await screen.findByRole("img", {
      name: "Synthetic lithium-cell Nyquist EIS, 4-cell balance & thermal-interlock schematic",
    });
    expect(screen.getByText("Load: PARKED SAFE (0 A)")).toBeInTheDocument();
    expect(screen.getByText("TC: OPEN CIRCUIT (Cell 2)")).toBeInTheDocument();
    expect(
      screen.getByText("EIS: R_ct 140.5 mΩ (POLARIZATION)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("1C Pulse: INTERLOCK TRIP (0 A)"),
    ).toBeInTheDocument();
    expect(screen.getByText("R_s")).toBeInTheDocument();
    expect(screen.getByText("R_s+R_ct")).toBeInTheDocument();
    expect(screen.getByText("81.4%")).toBeInTheDocument();
    expect(svg.querySelector("polyline")).not.toBeNull();
    expect(svg.querySelector('rect[fill="var(--graph-bg)"]')).not.toBeNull();
    expect(svg.querySelector('rect[fill="#ffffff"]')).toBeNull();
    active.unmount();
  });

  it("renders cleanroom 3-zone cascade, HEPA loading & 0.5 µm particle schematic cleanly in neutral and active fault states", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("cleanroom-hepa-pressure-cascade-triage", [
          {
            title: "Synthetic ISO-7 cleanroom & HEPA bench",
            rows: [
              [
                "Manometer zero & AHU boundary",
                "NOT ZEROED (manometer zero-check & non-certification scope pending)",
              ],
              ["3-zone pressure cascade", "not scanned"],
              ["Prefilter & HEPA static ΔP", "not read"],
              ["HEPA face vel & perimeter leak", "not scanned"],
              ["0.5 µm optical particle sweep", "not swept"],
              ["Airlock door seal & interlock", "not inspected"],
            ],
          },
        ])}
      />,
    );
    const neutralSvg = await screen.findByRole("img", {
      name: "Synthetic 3-zone cleanroom cascade, HEPA loading & 0.5 µm particle schematic",
    });
    expect(neutralSvg).toHaveAttribute("aria-labelledby");
    expect(neutralSvg.querySelector("title")).not.toBeNull();
    expect(neutralSvg.querySelector("desc")).not.toBeNull();
    expect(
      screen.getByRole("list", { name: "Schematic status indicators" }),
    ).toBeInTheDocument();
    expect(screen.getByText("Manometer: Unverified")).toBeInTheDocument();
    expect(
      screen.queryByText(
        /REVERSED|GASKET LEAK|LOADED|INTERLOCK FAIL|EXCEEDANCE/,
      ),
    ).toBeNull();
    neutral.unmount();

    const active = render(
      <BenchSchematic
        run={makeRun(
          "cleanroom-hepa-pressure-cascade-triage",
          [
            {
              title: "Synthetic ISO-7 cleanroom & HEPA bench",
              rows: [
                [
                  "Manometer zero & AHU boundary",
                  "AHU SAFE STANDBY (hold tag applied, damper/blower locked for maintenance)",
                ],
                [
                  "3-zone pressure cascade",
                  "Suite→Airlock -4.8 Pa, Airlock→Corridor +6.2 Pa (Suite vs Corr +1.4 Pa, REVERSAL ALERT)",
                ],
                [
                  "Prefilter & HEPA static ΔP",
                  "Prefilter 388.0 Pa (limit ≤ 250 Pa), HEPA 192.0 Pa (limit ≤ 350 Pa) (PREFILTER LOADED)",
                ],
                [
                  "HEPA face vel & perimeter leak",
                  "face vel 0.25 m/s, perimeter leak 0.124% (scan 3.0 cm/s, GASKET LEAK, LOW FACE VEL)",
                ],
                [
                  "0.5 µm optical particle sweep",
                  "614,200 /m³ @ 0.5 µm (limit ≤ 352,000 /m³, vol 28.3 L, ISO-7 EXCEEDANCE)",
                ],
                [
                  "Airlock door seal & interlock",
                  "INTERLOCK FAULT, seal gap 5.40 mm, leak 42.0 L/s (FAIL)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "scan_zone_pressure_cascade",
              label: "Scan cascade",
              params: {},
              clock_minutes: 2.5,
              events: [
                {
                  kind: "readout",
                  text: "Pressure reversal.",
                  data: {
                    dp_suite_to_airlock_pa: -4.8,
                    dp_airlock_to_corridor_pa: 6.2,
                    suite_vs_corridor_pa: 1.4,
                    reversal_alert: true,
                    cascade_pass: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "read_filter_static_pressure_drops",
              label: "Read filter ΔP",
              params: {},
              clock_minutes: 3.5,
              events: [
                {
                  kind: "readout",
                  text: "Prefilter loaded.",
                  data: {
                    prefilter_dp_pa: 388.0,
                    hepa_dp_pa: 192.0,
                    prefilter_alert: true,
                    hepa_dp_alert: false,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "scan_hepa_face_and_perimeter_leak",
              label: "Scan HEPA",
              params: { scan_speed_cm_s: 3.0 },
              clock_minutes: 5.5,
              events: [
                {
                  kind: "readout",
                  text: "Gasket bypass.",
                  data: {
                    face_velocity_m_s: 0.25,
                    perimeter_leak_pct: 0.124,
                    leak_alert: true,
                    velocity_alert: true,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "sweep_optical_particle_counter",
              label: "Sweep particles",
              params: { sample_volume_l: 28.3 },
              clock_minutes: 7.5,
              events: [
                {
                  kind: "readout",
                  text: "ISO-7 exceedance.",
                  data: {
                    particles_05_per_m3: 614200,
                    iso7_pass: false,
                  },
                },
              ],
            },
            {
              index: 4,
              name: "inspect_door_seal_and_interlock",
              label: "Inspect door",
              params: {},
              clock_minutes: 8.5,
              events: [
                {
                  kind: "readout",
                  text: "Door interlock fault.",
                  data: {
                    door_interlock_ok: false,
                    door_gap_mm: 5.4,
                    door_pass: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );

    const svg = await screen.findByRole("img", {
      name: "Synthetic 3-zone cleanroom cascade, HEPA loading & 0.5 µm particle schematic",
    });
    expect(
      screen.getByText("AHU: SAFE STANDBY (Hold Tag)"),
    ).toBeInTheDocument();
    expect(screen.getByText("Cascade: REVERSED (-4.8 Pa)")).toBeInTheDocument();
    expect(screen.getByText("HEPA: GASKET LEAK (0.124%)")).toBeInTheDocument();
    expect(
      screen.getByText("0.5 µm: 614,200 /m³ (ISO-7 FAIL)"),
    ).toBeInTheDocument();
    expect(screen.getByText("DOOR INTERLOCK FAIL!")).toBeInTheDocument();
    expect(screen.getByText("614,200 particles/m³")).toBeInTheDocument();
    expect(svg.querySelector('rect[fill="var(--graph-bg)"]')).not.toBeNull();
    expect(svg.querySelector('rect[fill="#ffffff"]')).toBeNull();
    expect(viewsSourceNoRed()).toBe(true);
    expect(
      svg.querySelectorAll('line[stroke="var(--paper)"][stroke-width="3.2"]'),
    ).toHaveLength(3);
    expect(
      svg.querySelector(
        '[fill="var(--legend-secondary)"], [stroke="var(--legend-secondary)"]',
      ),
    ).not.toBeNull();
    active.unmount();

    function viewsSourceNoRed(): boolean {
      const src = readFileSync(
        resolve(
          process.cwd(),
          "src/components/benchSchematics/wave16HardwareEnergyViews.tsx",
        ),
        "utf8",
      );
      return !src.includes("var(--red)");
    }
  });

  it.each([
    {
      fault: "sei-ohmic-rise",
      ocvPass: true,
      tcPass: true,
      rS: 82.5,
      rCt: 30.0,
      ohmicAlert: true,
      ctAlert: false,
      ampAlert: false,
      earlyCutoff: false,
      sagAlert: true,
      interlockTripped: false,
      expectedTexts: ["OHMIC RISE", "HIGH SAG", "Cells & TCs: PASS"],
    },
    {
      fault: "cathode-charge-transfer-polarization",
      ocvPass: true,
      tcPass: true,
      rS: 22.0,
      rCt: 140.5,
      ohmicAlert: false,
      ctAlert: true,
      ampAlert: false,
      earlyCutoff: false,
      sagAlert: false,
      interlockTripped: false,
      expectedTexts: ["POLARIZATION", "Cells & TCs: PASS"],
    },
    {
      fault: "cell-imbalance-cutoff",
      ocvPass: false,
      tcPass: true,
      rS: 21.0,
      rCt: 29.0,
      ohmicAlert: false,
      ctAlert: false,
      ampAlert: false,
      earlyCutoff: true,
      sagAlert: false,
      interlockTripped: false,
      expectedTexts: ["4S OCV: IMBALANCED", "Early 3.0 V Cutoff"],
    },
    {
      fault: "thermocouple-open-interlock",
      ocvPass: true,
      tcPass: false,
      rS: 20.5,
      rCt: 28.0,
      ohmicAlert: false,
      ctAlert: false,
      ampAlert: false,
      earlyCutoff: false,
      sagAlert: false,
      interlockTripped: true,
      expectedTexts: [
        "TC: OPEN CIRCUIT (Cell 2)",
        "1C Pulse: INTERLOCK TRIP (0 A)",
      ],
    },
  ])(
    "renders Battery EIS fault mode $fault accurately from readout.data",
    async ({
      ocvPass,
      tcPass,
      rS,
      rCt,
      ohmicAlert,
      ctAlert,
      ampAlert,
      earlyCutoff,
      sagAlert,
      interlockTripped,
      expectedTexts,
    }) => {
      const { container, unmount } = render(
        <BenchSchematic
          run={makeRun(
            "battery-eis-and-capacity-fade-triage",
            [
              {
                title: "Synthetic lithium-cell cycler & EIS bench",
                rows: [
                  [
                    "Enclosure thermal interlock",
                    "VERIFIED (enclosure closed, synthetic educational cycler armed)",
                  ],
                ],
              },
            ],
            [
              {
                index: 0,
                name: "scan_four_cell_ocv_balance",
                label: "Scan 4-cell OCV",
                params: {},
                clock_minutes: 2,
                events: [
                  {
                    kind: "readout",
                    text: "OCV scan",
                    data: {
                      cell_voltages_v: ocvPass
                        ? [3.85, 3.849, 3.851, 3.85]
                        : [3.85, 3.848, 3.562, 3.851],
                      spread_mv: ocvPass ? 2.0 : 289.0,
                      balance_pass: ocvPass,
                    },
                  },
                ],
              },
              {
                index: 1,
                name: "check_thermocouple_continuity",
                label: "Check TC",
                params: {},
                clock_minutes: 3,
                events: [
                  {
                    kind: "readout",
                    text: "TC check",
                    data: {
                      tc_pass: tcPass,
                      open_channel: tcPass ? null : "Cell 2",
                    },
                  },
                ],
              },
              {
                index: 2,
                name: "run_eis_sweep",
                label: "Run EIS",
                params: { ac_amplitude_mv: 10 },
                clock_minutes: 4,
                events: [
                  {
                    kind: "readout",
                    text: "EIS sweep",
                    data: {
                      r_s_mohm: rS,
                      r_ct_mohm: rCt,
                      ohmic_alert: ohmicAlert,
                      ct_alert: ctAlert,
                      amplitude_alert: ampAlert,
                      nyquist_points: [
                        { freq_hz: 1000, z_real_mohm: rS, z_neg_imag_mohm: 5 },
                        {
                          freq_hz: 1,
                          z_real_mohm: rS + rCt,
                          z_neg_imag_mohm: 2,
                        },
                      ],
                    },
                  },
                ],
              },
              {
                index: 3,
                name: "run_1c_discharge_pulse",
                label: "Run pulse",
                params: {},
                clock_minutes: 5,
                events: [
                  {
                    kind: "readout",
                    text: "Pulse",
                    data: {
                      interlock_tripped: interlockTripped,
                      early_cutoff: earlyCutoff,
                      sag_alert: sagAlert,
                    },
                  },
                ],
              },
              {
                index: 4,
                name: "audit_coulombic_efficiency_retention",
                label: "Audit CE",
                params: {},
                clock_minutes: 6,
                events: [
                  {
                    kind: "readout",
                    text: "CE audit",
                    data: {
                      capacity_retention_pct: interlockTripped ? 96.5 : 82.0,
                      coulombic_eff_pct: 99.4,
                      retention_pass: interlockTripped,
                      ce_pass: true,
                    },
                  },
                ],
              },
            ],
          )}
        />,
      );

      await screen.findByRole("img", {
        name: "Synthetic lithium-cell Nyquist EIS, 4-cell balance & thermal-interlock schematic",
      });
      for (const expectedText of expectedTexts) {
        expect(container.textContent).toContain(expectedText);
      }
      unmount();
    },
  );

  it("handles Battery EIS partial checks, NONLINEAR >15 mV, and malformed cell_voltages_v length !== 4 without regex fallbacks", async () => {
    const partial = render(
      <BenchSchematic
        run={makeRun(
          "battery-eis-and-capacity-fade-triage",
          [
            {
              title: "Synthetic lithium-cell cycler & EIS bench",
              rows: [
                // Deliberately misleading panel text to verify regex fallbacks are removed
                ["4S cell OCV & balance", "C1 3.85 V (PASS)"],
                [
                  "EIS Nyquist sweep (0.1 Hz–10 kHz)",
                  "10.0 mV AC: R_s 18.0 mΩ, R_ct 22.0 mΩ (PASS)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "scan_four_cell_ocv_balance",
              label: "Scan 4-cell OCV",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "OCV",
                  data: {
                    cell_voltages_v: [3.85, 3.84, 3.85], // length !== 4
                    spread_mv: 10.0,
                    balance_pass: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "run_eis_sweep",
              label: "Run EIS",
              params: { ac_amplitude_mv: 45 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "EIS",
                  data: {
                    r_s_mohm: 20.0,
                    r_ct_mohm: 28.0,
                    ohmic_alert: false,
                    ct_alert: false,
                    amplitude_alert: true,
                    nyquist_points: [
                      { freq_hz: 1000, z_real_mohm: 20, z_neg_imag_mohm: 4 },
                    ],
                  },
                },
              ],
            },
          ],
        )}
      />,
    );

    await screen.findByRole("img", {
      name: "Synthetic lithium-cell Nyquist EIS, 4-cell balance & thermal-interlock schematic",
    });
    expect(screen.getByText("OCV: PASS · TC: pending")).toBeInTheDocument();
    expect(screen.queryByText(/Cells & TCs: PASS/)).toBeNull();
    expect(
      screen.getAllByText(/NONLINEAR >15 mV/).length,
    ).toBeGreaterThanOrEqual(2);
    expect(screen.getAllByText("—")).toHaveLength(4);
    partial.unmount();
  });

  it.each([
    {
      fault: "hepa-gasket-bypass",
      dpSA: 16.0,
      dpAC: 14.5,
      reversalAlert: false,
      cascadePass: true,
      preDp: 110.0,
      preAlert: false,
      faceVel: 0.45,
      leakPct: 0.125,
      leakAlert: true,
      velAlert: false,
      doorPass: true,
      particles: 620000,
      iso7Pass: false,
      expectedTexts: [
        "HEPA: GASKET LEAK (0.125%)",
        "0.5 µm: 620,000 /m³ (ISO-7 FAIL)",
      ],
    },
    {
      fault: "exhaust-damper-reversal",
      dpSA: -4.2,
      dpAC: -2.0,
      reversalAlert: true,
      cascadePass: false,
      preDp: 115.0,
      preAlert: false,
      faceVel: 0.44,
      leakPct: 0.002,
      leakAlert: false,
      velAlert: false,
      doorPass: true,
      particles: 510000,
      iso7Pass: false,
      expectedTexts: [
        "Cascade: REVERSED (-4.2 Pa)",
        "REVERSED!",
        "Filters, HEPA & Door: PASS",
      ],
    },
    {
      fault: "prefilter-loading-drop",
      dpSA: 6.0,
      dpAC: 5.0,
      reversalAlert: false,
      cascadePass: false,
      preDp: 390.0,
      preAlert: true,
      faceVel: 0.24,
      leakPct: 0.002,
      leakAlert: false,
      velAlert: true,
      doorPass: true,
      particles: 440000,
      iso7Pass: false,
      expectedTexts: ["Prefilter: LOADED (390 Pa)", "LOW FACE VEL"],
    },
    {
      fault: "door-interlock-leak",
      dpSA: 3.5,
      dpAC: 2.8,
      reversalAlert: false,
      cascadePass: false,
      preDp: 105.0,
      preAlert: false,
      faceVel: 0.45,
      leakPct: 0.002,
      leakAlert: false,
      velAlert: false,
      doorPass: false,
      particles: 480000,
      iso7Pass: false,
      expectedTexts: ["Airlock Door: INTERLOCK FAIL", "DOOR INTERLOCK FAIL!"],
    },
  ])(
    "renders Cleanroom HEPA fault mode $fault accurately from readout.data",
    async ({
      dpSA,
      dpAC,
      reversalAlert,
      cascadePass,
      preDp,
      preAlert,
      faceVel,
      leakPct,
      leakAlert,
      velAlert,
      doorPass,
      particles,
      iso7Pass,
      expectedTexts,
    }) => {
      const { container, unmount } = render(
        <BenchSchematic
          run={makeRun(
            "cleanroom-hepa-pressure-cascade-triage",
            [
              {
                title: "Synthetic ISO-7 cleanroom & HEPA bench",
                rows: [
                  [
                    "Manometer zero & AHU boundary",
                    "ZEROED (0.0 Pa ambient ref, non-certification educational sim)",
                  ],
                ],
              },
            ],
            [
              {
                index: 0,
                name: "scan_zone_pressure_cascade",
                label: "Cascade",
                params: {},
                clock_minutes: 1,
                events: [
                  {
                    kind: "readout",
                    text: "Cascade",
                    data: {
                      dp_suite_to_airlock_pa: dpSA,
                      dp_airlock_to_corridor_pa: dpAC,
                      suite_vs_corridor_pa: dpSA + dpAC,
                      reversal_alert: reversalAlert,
                      cascade_pass: cascadePass,
                    },
                  },
                ],
              },
              {
                index: 1,
                name: "read_filter_static_pressure_drops",
                label: "Filter dP",
                params: {},
                clock_minutes: 2,
                events: [
                  {
                    kind: "readout",
                    text: "Filter",
                    data: {
                      prefilter_dp_pa: preDp,
                      hepa_dp_pa: 185.0,
                      prefilter_alert: preAlert,
                      hepa_dp_alert: false,
                      filters_pass: !preAlert,
                    },
                  },
                ],
              },
              {
                index: 2,
                name: "scan_hepa_face_and_perimeter_leak",
                label: "HEPA",
                params: {},
                clock_minutes: 3,
                events: [
                  {
                    kind: "readout",
                    text: "HEPA",
                    data: {
                      face_velocity_m_s: faceVel,
                      perimeter_leak_pct: leakPct,
                      speed_valid: true,
                      leak_alert: leakAlert,
                      velocity_alert: velAlert,
                      hepa_pass: !leakAlert && !velAlert,
                    },
                  },
                ],
              },
              {
                index: 3,
                name: "sweep_optical_particle_counter",
                label: "Particles",
                params: {},
                clock_minutes: 4,
                events: [
                  {
                    kind: "readout",
                    text: "Particles",
                    data: {
                      particles_05_per_m3: particles,
                      volume_valid: true,
                      iso7_pass: iso7Pass,
                    },
                  },
                ],
              },
              {
                index: 4,
                name: "inspect_door_seal_and_interlock",
                label: "Door",
                params: {},
                clock_minutes: 5,
                events: [
                  {
                    kind: "readout",
                    text: "Door",
                    data: {
                      door_pass: doorPass,
                    },
                  },
                ],
              },
            ],
          )}
        />,
      );

      await screen.findByRole("img", {
        name: "Synthetic 3-zone cleanroom cascade, HEPA loading & 0.5 µm particle schematic",
      });
      for (const expectedText of expectedTexts) {
        expect(container.textContent).toContain(expectedText);
      }
      unmount();
    },
  );

  it("handles Cleanroom HEPA partial checks, SCAN TOO FAST, UNDER-SAMPLED, and post-sweep prompt", async () => {
    // 1. Partial checks + speed_valid=false + volume_valid=false
    const invalidRun = render(
      <BenchSchematic
        run={makeRun(
          "cleanroom-hepa-pressure-cascade-triage",
          [
            {
              title: "Synthetic ISO-7 cleanroom & HEPA bench",
              rows: [
                [
                  "Manometer zero & AHU boundary",
                  "ZEROED (0.0 Pa ambient ref, non-certification educational sim)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "scan_hepa_face_and_perimeter_leak",
              label: "HEPA",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "HEPA",
                  data: {
                    face_velocity_m_s: 0.45,
                    perimeter_leak_pct: 0.002,
                    speed_valid: false,
                    leak_alert: false,
                    velocity_alert: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "sweep_optical_particle_counter",
              label: "Particles",
              params: {},
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Particles",
                  data: {
                    particles_05_per_m3: 45000,
                    volume_valid: false,
                    iso7_pass: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );

    await screen.findByRole("img", {
      name: "Synthetic 3-zone cleanroom cascade, HEPA loading & 0.5 µm particle schematic",
    });
    expect(screen.getAllByText(/SCAN TOO FAST/).length).toBeGreaterThanOrEqual(
      2,
    );
    expect(
      screen.getByText("0.5 µm: 45,000 /m³ (ISO-7 PASS · UNDER-SAMPLED)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("UNDER-SAMPLED (< 10 L) — re-run ≥ 10 L sweep"),
    ).toBeInTheDocument();
    expect(screen.queryByText("Filters, HEPA & Door: PASS")).toBeNull();
    invalidRun.unmount();

    // 2. Partial filter-only run + valid 28.3 L sweep updates post-sweep prompt
    const validSweep = render(
      <BenchSchematic
        run={makeRun(
          "cleanroom-hepa-pressure-cascade-triage",
          [
            {
              title: "Synthetic ISO-7 cleanroom & HEPA bench",
              rows: [
                [
                  "Manometer zero & AHU boundary",
                  "ZEROED (0.0 Pa ambient ref, non-certification educational sim)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "read_filter_static_pressure_drops",
              label: "Filter",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Filter",
                  data: {
                    prefilter_dp_pa: 110.0,
                    hepa_dp_pa: 185.0,
                    prefilter_alert: false,
                    hepa_dp_alert: false,
                    filters_pass: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "sweep_optical_particle_counter",
              label: "Particles",
              params: { sample_volume_l: 28.3 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Particles",
                  data: {
                    particles_05_per_m3: 45000,
                    volume_valid: true,
                    iso7_pass: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );

    await screen.findByRole("img", {
      name: "Synthetic 3-zone cleanroom cascade, HEPA loading & 0.5 µm particle schematic",
    });
    expect(screen.getByText("Filters: PASS · pending")).toBeInTheDocument();
    expect(screen.queryByText("Filters, HEPA & Door: PASS")).toBeNull();
    expect(
      screen.getByText(
        "Particle sweep complete — park AHU safe before sign-off",
      ),
    ).toBeInTheDocument();
    expect(screen.queryByText(/UNDER-SAMPLED/)).toBeNull();
    validSweep.unmount();
  });

  it("renders Wave 17 semiconductor MOSFET & photodiode schematic in neutral initial state and enforces theme/WCAG contrast", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("semiconductor-mosfet-iv-and-photodiode-triage", [])}
      />,
    );
    const svg = await screen.findByRole("img", {
      name: "Synthetic MOSFET transfer curve, gate-leakage & photodiode responsivity schematic",
    });
    expect(screen.getByText("ESD & SMU: Unverified")).toBeInTheDocument();
    expect(screen.getByText("Probe & Gate I_G: pending")).toBeInTheDocument();
    expect(screen.getByText("MOSFET V_th & R_on: pending")).toBeInTheDocument();
    expect(screen.getByText("Photodiode 850 nm: pending")).toBeInTheDocument();
    expect(
      screen.queryByText(/OXIDE LEAKAGE|HIGH R_on|V_th SHIFT|DARK SATURATION/),
    ).toBeNull();
    expect(svg.querySelector('rect[fill="var(--graph-bg)"]')).not.toBeNull();
    expect(svg.querySelector('rect[fill="#ffffff"]')).toBeNull();
    expect(
      svg.querySelectorAll('line[stroke="var(--paper)"][stroke-width="3.2"]'),
    ).toHaveLength(3);
    const src = readFileSync(
      resolve(
        process.cwd(),
        "src/components/benchSchematics/wave17MicrosystemsWaterViews.tsx",
      ),
      "utf8",
    );
    expect(src.includes("var(--red)")).toBe(false);
    neutral.unmount();
  });

  it.each([
    {
      fault: "gate-oxide-leakage",
      iGNa: 245.0,
      gateAlert: true,
      vTh: 0.81,
      vthAlert: false,
      rOn: 24.5,
      ronAlert: false,
      iDarkNa: 15.0,
      iIllumUa: 27.5,
      snrDb: 55.0,
      darkAlert: false,
      snrAlert: false,
      expectedTexts: [
        "OXIDE LEAKAGE",
        "MOSFET V_th & R_on: PASS",
        "Photodiode: PASS",
      ],
    },
    {
      fault: "series-contact-resistance",
      iGNa: 2.8,
      gateAlert: false,
      vTh: 0.79,
      vthAlert: false,
      rOn: 225.4,
      ronAlert: true,
      iDarkNa: 14.0,
      iIllumUa: 28.0,
      snrDb: 56.0,
      darkAlert: false,
      snrAlert: false,
      expectedTexts: [
        "Probe & Gate: PASS",
        "MOSFET: HIGH R_on (225.4 Ω)",
        "Photodiode: PASS",
      ],
    },
    {
      fault: "threshold-voltage-shift",
      iGNa: 3.1,
      gateAlert: false,
      vTh: 1.195,
      vthAlert: true,
      rOn: 32.0,
      ronAlert: false,
      iDarkNa: 18.0,
      iIllumUa: 27.0,
      snrDb: 54.5,
      darkAlert: false,
      snrAlert: false,
      expectedTexts: [
        "Probe & Gate: PASS",
        "MOSFET: V_th SHIFT (1.195 V)",
        "Photodiode: PASS",
      ],
    },
    {
      fault: "photodiode-dark-current-saturation",
      iGNa: 2.4,
      gateAlert: false,
      vTh: 0.82,
      vthAlert: false,
      rOn: 22.0,
      ronAlert: false,
      iDarkNa: 12400.0,
      iIllumUa: 24.5,
      snrDb: 8.6,
      darkAlert: true,
      snrAlert: true,
      expectedTexts: [
        "Probe & Gate: PASS",
        "MOSFET V_th & R_on: PASS",
        "DARK SATURATION",
        "SNR 8.6 dB",
      ],
    },
  ])(
    "renders Semiconductor MOSFET & Photodiode fault mode $fault accurately from readout.data",
    async ({
      iGNa,
      gateAlert,
      vTh,
      vthAlert,
      rOn,
      ronAlert,
      iDarkNa,
      iIllumUa,
      snrDb,
      darkAlert,
      snrAlert,
      expectedTexts,
    }) => {
      const { container, unmount } = render(
        <BenchSchematic
          run={makeRun(
            "semiconductor-mosfet-iv-and-photodiode-triage",
            [
              {
                title: "Synthetic semiconductor probe-station & SMU bench",
                rows: [
                  [
                    "ESD grounding & SMU compliance",
                    "PARKED SAFE (SMU 0.0 V relays open, optical shutter closed)",
                  ],
                ],
              },
            ],
            [
              {
                index: 0,
                name: "check_probe_continuity_zero_bias",
                label: "Continuity",
                params: {},
                clock_minutes: 1,
                events: [
                  {
                    kind: "readout",
                    text: "Continuity",
                    data: { continuity_pass: true, max_contact_ohm: 1.5 },
                  },
                ],
              },
              {
                index: 1,
                name: "measure_gate_leakage",
                label: "Gate",
                params: { v_gs_stress_v: 2.0 },
                clock_minutes: 2,
                events: [
                  {
                    kind: "readout",
                    text: "Gate",
                    data: {
                      i_g_na: iGNa,
                      gate_leakage_alert: gateAlert,
                      stress_valid: true,
                      over_stress: false,
                      under_stress: false,
                    },
                  },
                ],
              },
              {
                index: 2,
                name: "sweep_mosfet_transfer",
                label: "Transfer",
                params: { v_ds_bias_v: 2.5 },
                clock_minutes: 3,
                events: [
                  {
                    kind: "readout",
                    text: "Transfer",
                    data: {
                      v_th_v: vTh,
                      peak_gm_ms: 82.0,
                      vth_alert: vthAlert,
                      bias_valid: true,
                      compliance_tripped: false,
                      transfer_points: [
                        { v_gs_v: 0.0, i_d_ma: 0.0 },
                        { v_gs_v: 1.5, i_d_ma: 18.0 },
                        { v_gs_v: 3.0, i_d_ma: 88.0 },
                      ],
                    },
                  },
                ],
              },
              {
                index: 3,
                name: "sweep_mosfet_output",
                label: "Output",
                params: { v_gs_step_v: 2.5 },
                clock_minutes: 4,
                events: [
                  {
                    kind: "readout",
                    text: "Output",
                    data: {
                      r_on_ohm: rOn,
                      ron_alert: ronAlert,
                      step_valid: true,
                      compliance_tripped: false,
                    },
                  },
                ],
              },
              {
                index: 4,
                name: "measure_photodiode_responsivity",
                label: "Photodiode",
                params: { optical_power_uw: 50.0 },
                clock_minutes: 5,
                events: [
                  {
                    kind: "readout",
                    text: "Photodiode",
                    data: {
                      i_dark_na: iDarkNa,
                      i_illum_ua: iIllumUa,
                      optical_snr_db: snrDb,
                      dark_alert: darkAlert,
                      snr_alert: snrAlert,
                      power_valid: true,
                    },
                  },
                ],
              },
            ],
          )}
        />,
      );

      const svg = await screen.findByRole("img", {
        name: "Synthetic MOSFET transfer curve, gate-leakage & photodiode responsivity schematic",
      });
      expect(screen.getByText("SMU: PARKED SAFE (0 V)")).toBeInTheDocument();
      for (const expectedText of expectedTexts) {
        expect(container.textContent).toContain(expectedText);
      }
      expect(
        svg.querySelector(
          '[fill="var(--legend-secondary)"], [stroke="var(--legend-secondary)"]',
        ),
      ).not.toBeNull();
      unmount();
    },
  );

  it("handles Semiconductor MOSFET partial checks, COMPLIANCE TRIP, OVER-STRESS, OVER-POWER, and malformed transfer_points cleanly", async () => {
    const invalid = render(
      <BenchSchematic
        run={makeRun(
          "semiconductor-mosfet-iv-and-photodiode-triage",
          [
            {
              title: "Synthetic semiconductor probe-station & SMU bench",
              rows: [
                [
                  "ESD grounding & SMU compliance",
                  "VERIFIED (ESD grounded, SMU compliance 160 mA armed, non-operational sim)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "measure_gate_leakage",
              label: "Gate",
              params: { v_gs_stress_v: 4.5 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Gate",
                  data: {
                    i_g_na: 12.0,
                    gate_leakage_alert: false,
                    over_stress: true,
                    under_stress: false,
                    stress_valid: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "sweep_mosfet_transfer",
              label: "Transfer",
              params: { v_ds_bias_v: 2.5 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Transfer",
                  data: {
                    v_th_v: null,
                    vth_alert: false,
                    bias_valid: true,
                    transfer_points: [{ v_gs_v: 0.0 }], // malformed single point
                  },
                },
              ],
            },
            {
              index: 2,
              name: "sweep_mosfet_output",
              label: "Output",
              params: { v_gs_step_v: 4.0 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Output",
                  data: {
                    r_on_ohm: 18.0,
                    ron_alert: false,
                    over_step: true,
                    step_valid: false,
                    compliance_tripped: true,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "measure_photodiode_responsivity",
              label: "Photodiode",
              params: { optical_power_uw: 400.0 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "Photodiode",
                  data: {
                    i_dark_na: 15.0,
                    i_illum_ua: 118.0,
                    optical_snr_db: 50.0,
                    dark_alert: false,
                    snr_alert: false,
                    over_power: true,
                    power_valid: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );

    await screen.findByRole("img", {
      name: "Synthetic MOSFET transfer curve, gate-leakage & photodiode responsivity schematic",
    });
    expect(
      screen.getByText("Gate I_G: OVER-STRESS (>3.0 V)"),
    ).toBeInTheDocument();
    expect(screen.getByText("MOSFET I–V: COMPLIANCE TRIP")).toBeInTheDocument();
    expect(
      screen.getByText("Photodiode: OVER-POWER (>150 µW)"),
    ).toBeInTheDocument();
    expect(screen.queryByText(/Probe & Gate: PASS/)).toBeNull();
    expect(screen.queryByText(/MOSFET V_th & R_on: PASS/)).toBeNull();
    invalid.unmount();

    const partialSemiconductor = render(
      <BenchSchematic
        run={makeRun(
          "semiconductor-mosfet-iv-and-photodiode-triage",
          [],
          [
            {
              index: 0,
              name: "check_probe_continuity_zero_bias",
              label: "Continuity",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Continuity",
                  data: { continuity_pass: true, max_contact_ohm: 1.4 },
                },
              ],
            },
            {
              index: 1,
              name: "sweep_mosfet_output",
              label: "Output",
              params: { v_gs_step_v: 0.9 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Output",
                  data: {
                    r_on_ohm: 240.0,
                    ron_alert: true,
                    under_step: true,
                    over_step: false,
                    step_valid: false,
                    compliance_tripped: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    await screen.findByRole("img", {
      name: "Synthetic MOSFET transfer curve, gate-leakage & photodiode responsivity schematic",
    });
    expect(
      screen.getByText("Probe: PASS · Gate I_G: pending"),
    ).toBeInTheDocument();
    expect(screen.getByText("Output: LOW V_GS")).toBeInTheDocument();
    expect(screen.queryByText(/HIGH R_on/)).toBeNull();
    partialSemiconductor.unmount();

    const respOnly = render(
      <BenchSchematic
        run={makeRun(
          "semiconductor-mosfet-iv-and-photodiode-triage",
          [],
          [
            {
              index: 0,
              name: "measure_photodiode_responsivity",
              label: "Photodiode",
              params: { optical_power_uw: 50.0 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Photodiode",
                  data: {
                    i_dark_na: 16.0,
                    i_illum_ua: 8.5,
                    optical_snr_db: 28.0,
                    dark_alert: false,
                    resp_alert: true,
                    snr_alert: false,
                    power_valid: true,
                    photodiode_pass: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const respSvg = await screen.findByRole("img", {
      name: "Synthetic MOSFET transfer curve, gate-leakage & photodiode responsivity schematic",
    });
    expect(
      screen.getByText("Photodiode: LOW RESPONSIVITY (8.50 µA · SNR 28.0 dB)"),
    ).toBeInTheDocument();
    expect(respSvg.textContent).toContain("LOW RESP!");
    expect(screen.queryByText(/DARK SATURATION|DARK SAT!/)).toBeNull();
    respOnly.unmount();

    const snrOnly = render(
      <BenchSchematic
        run={makeRun(
          "semiconductor-mosfet-iv-and-photodiode-triage",
          [],
          [
            {
              index: 0,
              name: "measure_photodiode_responsivity",
              label: "Photodiode",
              params: { optical_power_uw: 50.0 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Photodiode",
                  data: {
                    i_dark_na: 180.0,
                    i_illum_ua: 22.0,
                    optical_snr_db: 14.2,
                    dark_alert: false,
                    resp_alert: false,
                    snr_alert: true,
                    power_valid: true,
                    photodiode_pass: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const snrSvg = await screen.findByRole("img", {
      name: "Synthetic MOSFET transfer curve, gate-leakage & photodiode responsivity schematic",
    });
    expect(
      screen.getByText("Photodiode: LOW OPTICAL SNR (14.2 dB)"),
    ).toBeInTheDocument();
    expect(snrSvg.textContent).toContain("LOW SNR!");
    expect(screen.queryByText(/DARK SATURATION|DARK SAT!/)).toBeNull();
    snrOnly.unmount();

    const pdCheckFailed = render(
      <BenchSchematic
        run={makeRun(
          "semiconductor-mosfet-iv-and-photodiode-triage",
          [],
          [
            {
              index: 0,
              name: "measure_photodiode_responsivity",
              label: "Photodiode",
              params: { optical_power_uw: 50.0 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Photodiode",
                  data: {
                    i_dark_na: 18.0,
                    i_illum_ua: 24.0,
                    optical_snr_db: 32.0,
                    dark_alert: false,
                    resp_alert: false,
                    snr_alert: false,
                    power_valid: true,
                    photodiode_pass: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const pdFailSvg = await screen.findByRole("img", {
      name: "Synthetic MOSFET transfer curve, gate-leakage & photodiode responsivity schematic",
    });
    expect(
      screen.getByText("Photodiode: CHECK FAILED (SNR 32.0 dB)"),
    ).toBeInTheDocument();
    expect(pdFailSvg.textContent).toContain("CHECK FAIL!");
    expect(screen.queryByText(/Photodiode 850 nm: pending/)).toBeNull();
    expect(screen.queryByText(/Photodiode: PASS/)).toBeNull();
    pdCheckFailed.unmount();

    const transferWarnThenRonAlert = render(
      <BenchSchematic
        run={makeRun(
          "semiconductor-mosfet-iv-and-photodiode-triage",
          [],
          [
            {
              index: 0,
              name: "sweep_mosfet_transfer",
              label: "Transfer",
              params: { v_ds_bias_v: 4.0 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Transfer",
                  data: {
                    v_th_v: 0.78,
                    peak_gm_ms: 85.0,
                    vth_alert: false,
                    over_bias: true,
                    under_bias: false,
                    bias_valid: false,
                    compliance_tripped: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "sweep_mosfet_output",
              label: "Output",
              params: { v_gs_step_v: 2.5 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Output",
                  data: {
                    r_on_ohm: 210.0,
                    ron_alert: true,
                    over_step: false,
                    under_step: false,
                    step_valid: true,
                    compliance_tripped: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    await screen.findByRole("img", {
      name: "Synthetic MOSFET transfer curve, gate-leakage & photodiode responsivity schematic",
    });
    expect(screen.getByText("MOSFET: HIGH R_on (210.0 Ω)")).toBeInTheDocument();
    expect(screen.queryByText("Transfer: V_DS OVER-STRESS")).toBeNull();
    transferWarnThenRonAlert.unmount();
  });

  it("renders Wave 17 water RO & UV-C schematic in neutral initial state with threshold halo underlays", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("water-ro-membrane-fouling-and-uv-triage", [])}
      />,
    );
    const svg = await screen.findByRole("img", {
      name: "Synthetic 3-stage RO membrane, UV-C reactor & permeate conductivity schematic",
    });
    expect(screen.getByText("Isolation: Unverified")).toBeInTheDocument();
    expect(screen.getByText("Cal, ΔP & Flux: pending")).toBeInTheDocument();
    expect(screen.getByText("Permeate Salt Rej: pending")).toBeInTheDocument();
    expect(screen.getByText("254 nm UV-C: pending")).toBeInTheDocument();
    expect(
      screen.queryByText(/SCALING|BYPASS|SLEEVE FOULING|CAL DRIFT/),
    ).toBeNull();
    expect(
      svg.querySelectorAll('line[stroke="var(--paper)"][stroke-width="3.2"]'),
    ).toHaveLength(3);
    neutral.unmount();
  });

  it.each([
    {
      fault: "membrane-scaling-flux-drop",
      calPass: true,
      calErr: 0.9,
      dpBar: 3.65,
      dpAlert: true,
      fluxLmh: 10.4,
      fluxAlert: true,
      permCond: 4.8,
      saltRej: 99.1,
      bypassAlert: false,
      rejPass: true,
      uvtPct: 95.0,
      fluence: 86.0,
      uvtAlert: false,
      fluenceAlert: false,
      expectedTexts: [
        "RO Scaling: ΔP 3.65 bar · Flux 10.4 LMH",
        "SCALING / FLUX DROP!",
        "Permeate: PASS",
        "UV-C: PASS",
      ],
    },
    {
      fault: "o-ring-permeate-bypass",
      calPass: true,
      calErr: 1.1,
      dpBar: 1.05,
      dpAlert: false,
      fluxLmh: 28.4,
      fluxAlert: false,
      permCond: 64.5,
      saltRej: 87.8,
      bypassAlert: true,
      rejPass: false,
      uvtPct: 94.5,
      fluence: 84.5,
      uvtAlert: false,
      fluenceAlert: false,
      expectedTexts: [
        "Cal, ΔP & Flux: PASS",
        "O-RING BYPASS",
        "O-RING PERMEATE BYPASS!",
        "UV-C: PASS",
      ],
    },
    {
      fault: "uv-quartz-sleeve-fouling",
      calPass: true,
      calErr: 0.7,
      dpBar: 0.95,
      dpAlert: false,
      fluxLmh: 27.6,
      fluxAlert: false,
      permCond: 4.5,
      saltRej: 99.15,
      bypassAlert: false,
      rejPass: true,
      uvtPct: 54.0,
      fluence: 14.2,
      uvtAlert: true,
      fluenceAlert: true,
      expectedTexts: [
        "Cal, ΔP & Flux: PASS",
        "Permeate: PASS",
        "UV-C: SLEEVE FOULING",
        "QUARTZ SLEEVE FOULED!",
      ],
    },
    {
      fault: "feed-conductivity-probe-drift",
      calPass: false,
      calErr: 21.4,
      dpBar: 1.0,
      dpAlert: false,
      fluxLmh: 28.1,
      fluxAlert: false,
      permCond: 4.4,
      saltRej: 99.18,
      bypassAlert: false,
      rejPass: true,
      uvtPct: 95.5,
      fluence: 87.0,
      uvtAlert: false,
      fluenceAlert: false,
      expectedTexts: [
        "Probe Cal: DRIFT (21.4%)",
        "CAL DRIFT (21.4%)",
        "Permeate: PASS",
        "UV-C: PASS",
      ],
    },
  ])(
    "renders Water RO & UV-C fault mode $fault accurately from readout.data",
    async ({
      calPass,
      calErr,
      dpBar,
      dpAlert,
      fluxLmh,
      fluxAlert,
      permCond,
      saltRej,
      bypassAlert,
      rejPass,
      uvtPct,
      fluence,
      uvtAlert,
      fluenceAlert,
      expectedTexts,
    }) => {
      const { container, unmount } = render(
        <BenchSchematic
          run={makeRun(
            "water-ro-membrane-fouling-and-uv-triage",
            [
              {
                title: "Synthetic non-potable RO membrane & UV-C skid",
                rows: [
                  [
                    "Skid isolation & non-potable scope",
                    "DEPRESSURIZED SAFE (0.0 bar RO vessel, UV shuttered, hold tag applied)",
                  ],
                ],
              },
            ],
            [
              {
                index: 0,
                name: "check_conductivity_probe_cal",
                label: "Cal",
                params: {},
                clock_minutes: 1,
                events: [
                  {
                    kind: "readout",
                    text: "Cal",
                    data: { max_abs_error_pct: calErr, cal_pass: calPass },
                  },
                ],
              },
              {
                index: 1,
                name: "scan_ro_feed_and_dp",
                label: "Feed",
                params: {},
                clock_minutes: 2,
                events: [
                  {
                    kind: "readout",
                    text: "Feed",
                    data: {
                      feed_cond_measured_us_cm: 530.0,
                      membrane_dp_bar: dpBar,
                      dp_alert: dpAlert,
                    },
                  },
                ],
              },
              {
                index: 2,
                name: "run_ro_permeate_flux_test",
                label: "Flux",
                params: { feed_pressure_bar: 12.0 },
                clock_minutes: 3,
                events: [
                  {
                    kind: "readout",
                    text: "Flux",
                    data: {
                      feed_pressure_bar: 12.0,
                      flux_lmh: fluxLmh,
                      flux_alert: fluxAlert,
                      under_pressure: false,
                      over_pressure: false,
                      pressure_valid: true,
                    },
                  },
                ],
              },
              {
                index: 3,
                name: "audit_permeate_salt_rejection",
                label: "Rejection",
                params: {},
                clock_minutes: 4,
                events: [
                  {
                    kind: "readout",
                    text: "Rejection",
                    data: {
                      permeate_cond_us_cm: permCond,
                      salt_rejection_pct: saltRej,
                      bypass_alert: bypassAlert,
                      rejection_alert: !rejPass,
                      permeate_cond_alert: permCond > 30,
                      rejection_pass: rejPass,
                    },
                  },
                ],
              },
              {
                index: 4,
                name: "measure_uvc_fluence_and_uvt",
                label: "UV-C",
                params: { flow_lpm: 5.0 },
                clock_minutes: 5,
                events: [
                  {
                    kind: "readout",
                    text: "UV-C",
                    data: {
                      uvt_254_pct: uvtPct,
                      delivered_fluence_mj_cm2: fluence,
                      uvt_alert: uvtAlert,
                      fluence_alert: fluenceAlert,
                      under_flow: false,
                      over_flow: false,
                      flow_valid: true,
                    },
                  },
                ],
              },
            ],
          )}
        />,
      );

      const svg = await screen.findByRole("img", {
        name: "Synthetic 3-stage RO membrane, UV-C reactor & permeate conductivity schematic",
      });
      expect(
        screen.getByText("RO Skid: DEPRESSURIZED (0 bar)"),
      ).toBeInTheDocument();
      for (const expectedText of expectedTexts) {
        expect(container.textContent).toContain(expectedText);
      }
      expect(
        svg.querySelector(
          '[fill="var(--legend-secondary)"], [stroke="var(--legend-secondary)"]',
        ),
      ).not.toBeNull();
      unmount();
    },
  );

  it("handles Water RO & UV-C partial checks, out-of-window flow/pressure gating, and LOW SALT REJECTION", async () => {
    const outOfSpec = render(
      <BenchSchematic
        run={makeRun(
          "water-ro-membrane-fouling-and-uv-triage",
          [
            {
              title: "Synthetic non-potable RO membrane & UV-C skid",
              rows: [
                [
                  "Skid isolation & non-potable scope",
                  "VERIFIED (lab-utility bypass isolated, non-potable educational sim)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "check_conductivity_probe_cal",
              label: "Cal",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Cal",
                  data: { max_abs_error_pct: 1.0, cal_pass: true },
                },
              ],
            },
            {
              index: 1,
              name: "run_ro_permeate_flux_test",
              label: "Flux",
              params: { feed_pressure_bar: 7.0 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Flux",
                  data: {
                    feed_pressure_bar: 7.0,
                    flux_lmh: 12.0,
                    flux_alert: true,
                    over_pressure: false,
                    under_pressure: true,
                    pressure_valid: false,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "measure_uvc_fluence_and_uvt",
              label: "UV-C",
              params: { flow_lpm: 14.0 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "UV-C",
                  data: {
                    uvt_254_pct: 95.0,
                    delivered_fluence_mj_cm2: 31.0,
                    uvt_alert: false,
                    fluence_alert: true,
                    over_flow: true,
                    under_flow: false,
                    flow_valid: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );

    const outOfSpecSvg = await screen.findByRole("img", {
      name: "Synthetic 3-stage RO membrane, UV-C reactor & permeate conductivity schematic",
    });
    expect(
      screen.getByText("RO Flux: UNDER-PRESSURE (<10 bar)"),
    ).toBeInTheDocument();
    expect(screen.getByText("UV-C: OVER-FLOW (>8 L/min)")).toBeInTheDocument();
    expect(outOfSpecSvg.textContent).not.toContain("SCALING / FLUX DROP!");
    expect(outOfSpecSvg.textContent).not.toContain("QUARTZ SLEEVE FOULED!");
    expect(screen.queryByText(/RO Scaling|SLEEVE FOULING/)).toBeNull();
    expect(screen.queryByText(/Cal, ΔP & Flux: PASS/)).toBeNull();
    outOfSpec.unmount();

    const partialWater = render(
      <BenchSchematic
        run={makeRun(
          "water-ro-membrane-fouling-and-uv-triage",
          [],
          [
            {
              index: 0,
              name: "check_conductivity_probe_cal",
              label: "Cal",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Cal",
                  data: { max_abs_error_pct: 0.8, cal_pass: true },
                },
              ],
            },
            {
              index: 1,
              name: "audit_permeate_salt_rejection",
              label: "Rejection",
              params: {},
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Rejection",
                  data: {
                    permeate_cond_us_cm: 22.0,
                    salt_rejection_pct: 95.8,
                    bypass_alert: false,
                    rejection_alert: true,
                    permeate_cond_alert: false,
                    rejection_pass: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const partialSvg = await screen.findByRole("img", {
      name: "Synthetic 3-stage RO membrane, UV-C reactor & permeate conductivity schematic",
    });
    expect(screen.getByText("Cal: PASS · pending")).toBeInTheDocument();
    expect(partialSvg.textContent).toContain("LOW SALT REJECTION!");
    partialWater.unmount();
  });

  it("renders Wave 18 buck converter schematic in neutral initial state and enforces theme/WCAG contrast", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("power-converter-buck-thermal-and-gate-drive-triage", [])}
      />,
    );
    const svg = await screen.findByRole("img", {
      name: "Synthetic buck converter switching waveform, ripple & thermal junction schematic",
    });
    expect(screen.getByText("Supply: Unverified")).toBeInTheDocument();
    expect(
      screen.getByText("Continuity & Gate Drive: pending"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Ripple ΔI_L & Efficiency: pending"),
    ).toBeInTheDocument();
    expect(screen.getByText("IR Thermal T_J: pending")).toBeInTheDocument();
    expect(
      screen.queryByText(/SHOOT-THROUGH|CORE SATURATION|V_GS RINGING|TIM VOID/),
    ).toBeNull();
    expect(svg.querySelector('rect[fill="var(--graph-bg)"]')).not.toBeNull();
    expect(svg.querySelector('rect[fill="#ffffff"]')).toBeNull();
    expect(
      svg.querySelectorAll('line[stroke="var(--paper)"][stroke-width="3.2"]'),
    ).toHaveLength(4);
    const src = readFileSync(
      resolve(
        process.cwd(),
        "src/components/benchSchematics/wave18PowerImagingViews.tsx",
      ),
      "utf8",
    );
    expect(src.includes("var(--red)")).toBe(false);
    neutral.unmount();
  });

  it.each([
    {
      fault: "deadtime-shoot-through",
      vGsPeak: 11.4,
      deadtimeNs: 3.5,
      shootPeakA: 8.8,
      noLoadPowerW: 4.4,
      shootSpikeAlert: true,
      noLoadAlert: true,
      vgsAlert: false,
      deltaIL: 2.9,
      rippleAlert: false,
      effPct: 85.4,
      effAlert: true,
      tJ: 68.0,
      rThetaCa: 2.8,
      tjAlert: false,
      rthAlert: false,
      expectedTexts: [
        "SHOOT-THROUGH",
        "Efficiency: LOW (85.4%)",
        "IR Thermal: PASS",
      ],
    },
    {
      fault: "inductor-core-saturation",
      vGsPeak: 11.2,
      deadtimeNs: 54.0,
      shootPeakA: 0.9,
      noLoadPowerW: 0.55,
      shootSpikeAlert: false,
      noLoadAlert: false,
      vgsAlert: false,
      deltaIL: 10.6,
      rippleAlert: true,
      effPct: 86.9,
      effAlert: true,
      tJ: 48.5,
      rThetaCa: 2.7,
      tjAlert: false,
      rthAlert: false,
      expectedTexts: [
        "Continuity & Gate: PASS",
        "CORE SATURATION",
        "IR Thermal: PASS",
      ],
    },
    {
      fault: "gate-drive-ringing-overshoot",
      vGsPeak: 18.6,
      deadtimeNs: 52.0,
      shootPeakA: 0.85,
      noLoadPowerW: 0.56,
      shootSpikeAlert: false,
      noLoadAlert: false,
      vgsAlert: true,
      deltaIL: 2.85,
      rippleAlert: false,
      effPct: 93.8,
      effAlert: false,
      tJ: 43.2,
      rThetaCa: 2.6,
      tjAlert: false,
      rthAlert: false,
      expectedTexts: [
        "V_GS RINGING (18.6 V)",
        "Ripple & Eff: PASS",
        "IR Thermal: PASS",
      ],
    },
    {
      fault: "heatsink-tim-void-thermal",
      vGsPeak: 11.1,
      deadtimeNs: 55.0,
      shootPeakA: 0.8,
      noLoadPowerW: 0.54,
      shootSpikeAlert: false,
      noLoadAlert: false,
      vgsAlert: false,
      deltaIL: 2.88,
      rippleAlert: false,
      effPct: 95.1,
      effAlert: false,
      tJ: 138.4,
      rThetaCa: 37.8,
      tjAlert: true,
      rthAlert: true,
      expectedTexts: [
        "Continuity & Gate: PASS",
        "Ripple & Eff: PASS",
        "TIM VOID",
      ],
    },
  ])(
    "renders Wave 18 buck converter fault mode $fault accurately from readout.data",
    async ({
      vGsPeak,
      deadtimeNs,
      shootPeakA,
      noLoadPowerW,
      shootSpikeAlert,
      noLoadAlert,
      vgsAlert,
      deltaIL,
      rippleAlert,
      effPct,
      effAlert,
      tJ,
      rThetaCa,
      tjAlert,
      rthAlert,
      expectedTexts,
    }) => {
      const { container, unmount } = render(
        <BenchSchematic
          run={makeRun(
            "power-converter-buck-thermal-and-gate-drive-triage",
            [
              {
                title:
                  "Synthetic 24 V -> 12 V synchronous buck converter bench",
                rows: [
                  [
                    "Supply isolation & current limit",
                    "PARKED SAFE (PWM disabled, DC bus discharged to 0.0 V)",
                  ],
                ],
              },
            ],
            [
              {
                index: 0,
                name: "check_zero_power_continuity_and_bus_discharge",
                label: "Continuity",
                params: {},
                clock_minutes: 1,
                events: [
                  {
                    kind: "readout",
                    text: "Continuity",
                    data: { continuity_pass: true },
                  },
                ],
              },
              {
                index: 1,
                name: "capture_gate_drive_deadtime",
                label: "Gate",
                params: { freq_khz: 100.0 },
                clock_minutes: 2,
                events: [
                  {
                    kind: "readout",
                    text: "Gate",
                    data: {
                      v_gs_peak_v: vGsPeak,
                      deadtime_ns: deadtimeNs,
                      shoot_through_peak_a: shootPeakA,
                      no_load_power_w: noLoadPowerW,
                      shoot_through_spike_alert: shootSpikeAlert,
                      no_load_power_alert: noLoadAlert,
                      vgs_overshoot_alert: vgsAlert,
                      over_freq: false,
                      under_freq: false,
                      freq_valid: true,
                      gate_waveform: [
                        { t_ns: 0, v_gs_v: 0, i_sw_a: 0 },
                        { t_ns: 20, v_gs_v: vGsPeak, i_sw_a: shootPeakA },
                        { t_ns: 60, v_gs_v: 10.0, i_sw_a: 0.2 },
                      ],
                    },
                  },
                ],
              },
              {
                index: 2,
                name: "capture_inductor_ripple",
                label: "Ripple",
                params: { load_current_a: 5.0 },
                clock_minutes: 3,
                events: [
                  {
                    kind: "readout",
                    text: "Ripple",
                    data: {
                      delta_i_l_a: deltaIL,
                      l_eff_uh: rippleAlert ? 6.2 : 21.4,
                      ripple_alert: rippleAlert,
                      over_load: false,
                      under_load: false,
                      load_valid: true,
                      inductor_waveform: [
                        { phase_pct: 0, i_l_a: 3.5 },
                        { phase_pct: 50, i_l_a: 3.5 + deltaIL },
                        { phase_pct: 100, i_l_a: 3.5 },
                      ],
                    },
                  },
                ],
              },
              {
                index: 3,
                name: "measure_efficiency_loss_balance",
                label: "Efficiency",
                params: {},
                clock_minutes: 4,
                events: [
                  {
                    kind: "readout",
                    text: "Efficiency",
                    data: {
                      efficiency_pct: effPct,
                      efficiency_alert: effAlert,
                    },
                  },
                ],
              },
              {
                index: 4,
                name: "run_ir_thermal_scan",
                label: "Thermal",
                params: { dwell_s: 300.0 },
                clock_minutes: 5,
                events: [
                  {
                    kind: "readout",
                    text: "Thermal",
                    data: {
                      t_junction_c: tJ,
                      r_theta_ca_c_w: rThetaCa,
                      tj_alert: tjAlert,
                      r_theta_ca_alert: rthAlert,
                      over_soak: false,
                      under_soak: false,
                      dwell_valid: true,
                      thermal_pass: !tjAlert && !rthAlert,
                    },
                  },
                ],
              },
            ],
          )}
        />,
      );

      const svg = await screen.findByRole("img", {
        name: "Synthetic buck converter switching waveform, ripple & thermal junction schematic",
      });
      expect(screen.getByText("PWM: PARKED SAFE (0 V)")).toBeInTheDocument();
      for (const expectedText of expectedTexts) {
        expect(container.textContent).toContain(expectedText);
      }
      expect(
        svg.querySelector(
          '[fill="var(--legend-secondary)"], [stroke="var(--legend-secondary)"]',
        ),
      ).not.toBeNull();
      unmount();
    },
  );

  it("handles Wave 18 buck partial checks and realistic out-of-window warning priority without false hardware attribution", async () => {
    const partial = render(
      <BenchSchematic
        run={makeRun(
          "power-converter-buck-thermal-and-gate-drive-triage",
          [],
          [
            {
              index: 0,
              name: "check_zero_power_continuity_and_bus_discharge",
              label: "Continuity",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Continuity",
                  data: { continuity_pass: true },
                },
              ],
            },
            {
              index: 1,
              name: "capture_inductor_ripple",
              label: "Ripple",
              params: { load_current_a: 5.0 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Ripple",
                  data: {
                    delta_i_l_a: 2.9,
                    l_eff_uh: 21.5,
                    ripple_alert: false,
                    over_load: false,
                    under_load: false,
                    load_valid: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    await screen.findByRole("img", {
      name: "Synthetic buck converter switching waveform, ripple & thermal junction schematic",
    });
    expect(
      screen.getByText("Continuity: PASS · Gate Drive: pending"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Ripple: PASS · Efficiency: pending"),
    ).toBeInTheDocument();
    expect(screen.queryByText(/Continuity & Gate: PASS/)).toBeNull();
    expect(screen.queryByText(/Ripple & Eff: PASS/)).toBeNull();
    partial.unmount();

    const outOfWindow = render(
      <BenchSchematic
        run={makeRun(
          "power-converter-buck-thermal-and-gate-drive-triage",
          [],
          [
            {
              index: 0,
              name: "capture_gate_drive_deadtime",
              label: "Gate",
              params: { freq_khz: 320.0 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Gate",
                  data: {
                    v_gs_peak_v: 11.4,
                    deadtime_ns: 52.0,
                    shoot_through_peak_a: 0.9,
                    no_load_power_w: 2.85,
                    shoot_through_spike_alert: false,
                    no_load_power_alert: true,
                    vgs_overshoot_alert: false,
                    over_freq: true,
                    under_freq: false,
                    freq_valid: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "capture_inductor_ripple",
              label: "Ripple",
              params: { load_current_a: 11.5 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Ripple",
                  data: {
                    delta_i_l_a: 9.8,
                    l_eff_uh: 6.1,
                    ripple_alert: true,
                    over_load: true,
                    under_load: false,
                    load_valid: false,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "run_ir_thermal_scan",
              label: "Thermal",
              params: { dwell_s: 850.0 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Thermal",
                  data: {
                    t_junction_c: 121.0,
                    r_theta_ca_c_w: 2.9,
                    tj_alert: true,
                    r_theta_ca_alert: false,
                    over_soak: true,
                    under_soak: false,
                    dwell_valid: false,
                    thermal_pass: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const oowSvg = await screen.findByRole("img", {
      name: "Synthetic buck converter switching waveform, ripple & thermal junction schematic",
    });
    expect(
      screen.getByText("Gate Drive: OVER-FREQ (>200 kHz)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Inductor Ripple: OVER-LOAD (>8 A)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("IR Thermal: OVER-SOAK (>600 s)"),
    ).toBeInTheDocument();
    expect(oowSvg.textContent).not.toContain("SHOOT-THROUGH!");
    expect(oowSvg.textContent).not.toContain("SATURATED!");
    expect(oowSvg.textContent).not.toContain("TIM VOID!");
    outOfWindow.unmount();
  });

  it("renders Wave 18 biomedical imaging phantom schematic in neutral initial state with threshold halo underlays", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("biomedical-imaging-phantom-ct-mri-snr-triage", [])}
      />,
    );
    const svg = await screen.findByRole("img", {
      name: "Synthetic CT, MRI B₀/RF & ultrasound phantom QA schematic",
    });
    expect(screen.getByText("Phantom Scope: Unverified")).toBeInTheDocument();
    expect(screen.getByText("Align & CT HU: pending")).toBeInTheDocument();
    expect(screen.getByText("MRI B₀ & RF Coil: pending")).toBeInTheDocument();
    expect(screen.getByText("Ultrasound 5 MHz: pending")).toBeInTheDocument();
    expect(
      screen.queryByText(/CAL DRIFT|SHIM INHOMOG|LOW SNR|AIR-GAP/),
    ).toBeNull();
    expect(
      svg.querySelectorAll('line[stroke="var(--paper)"][stroke-width="3.2"]'),
    ).toHaveLength(4);
    neutral.unmount();
  });

  it.each([
    {
      fault: "ct-water-hu-calibration-drift",
      waterHu: 19.4,
      airHu: -962.0,
      ctAlert: true,
      fwhmHz: 11.4,
      distMm: 0.5,
      b0Alert: false,
      mriSnr: 145.0,
      unifPct: 92.0,
      rfAlert: false,
      usSnr: 33.4,
      usPen: 14.1,
      usRefl: 7.5,
      usAlert: false,
      expectedTexts: [
        "CT: HU CAL DRIFT (+19.4 HU)",
        "MRI B₀ & RF: PASS",
        "Ultrasound: PASS",
      ],
    },
    {
      fault: "mri-b0-shim-inhomogeneity",
      waterHu: 0.4,
      airHu: -1001.0,
      ctAlert: false,
      fwhmHz: 78.2,
      distMm: 4.5,
      b0Alert: true,
      mriSnr: 140.0,
      unifPct: 91.5,
      rfAlert: false,
      usSnr: 34.0,
      usPen: 14.2,
      usRefl: 8.0,
      usAlert: false,
      expectedTexts: [
        "Align & CT HU: PASS",
        "B₀ SHIM INHOMOG",
        "Ultrasound: PASS",
      ],
    },
    {
      fault: "mri-rf-coil-snr-degradation",
      waterHu: -0.6,
      airHu: -999.0,
      ctAlert: false,
      fwhmHz: 12.1,
      distMm: 0.55,
      b0Alert: false,
      mriSnr: 31.4,
      unifPct: 61.5,
      rfAlert: true,
      usSnr: 32.8,
      usPen: 13.9,
      usRefl: 7.2,
      usAlert: false,
      expectedTexts: [
        "Align & CT HU: PASS",
        "RF COIL LOW SNR",
        "Ultrasound: PASS",
      ],
    },
    {
      fault: "ultrasound-acoustic-coupling-airgap",
      waterHu: 0.5,
      airHu: -1002.0,
      ctAlert: false,
      fwhmHz: 11.8,
      distMm: 0.48,
      b0Alert: false,
      mriSnr: 148.0,
      unifPct: 93.0,
      rfAlert: false,
      usSnr: 11.4,
      usPen: 4.8,
      usRefl: 68.0,
      usAlert: true,
      expectedTexts: [
        "Align & CT HU: PASS",
        "MRI B₀ & RF: PASS",
        "AIR-GAP COUPLING",
      ],
    },
  ])(
    "renders Wave 18 biomedical imaging fault mode $fault accurately from readout.data",
    async ({
      waterHu,
      airHu,
      ctAlert,
      fwhmHz,
      distMm,
      b0Alert,
      mriSnr,
      unifPct,
      rfAlert,
      usSnr,
      usPen,
      usRefl,
      usAlert,
      expectedTexts,
    }) => {
      const { container, unmount } = render(
        <BenchSchematic
          run={makeRun(
            "biomedical-imaging-phantom-ct-mri-snr-triage",
            [
              {
                title: "Synthetic CT, 1.5 T MRI & ultrasound QA phantom bench",
                rows: [
                  [
                    "Phantom-only scope & interlocks",
                    "PARKED SAFE (X-ray/RF/US transmit inhibited, synthetic phantom standby)",
                  ],
                ],
              },
            ],
            [
              {
                index: 0,
                name: "inspect_phantom_alignment_and_temp",
                label: "Align",
                params: {},
                clock_minutes: 1,
                events: [
                  {
                    kind: "readout",
                    text: "Align",
                    data: { alignment_pass: true },
                  },
                ],
              },
              {
                index: 1,
                name: "acquire_ct_hu_linearity_scan",
                label: "CT",
                params: { tube_kv: 100.0 },
                clock_minutes: 2,
                events: [
                  {
                    kind: "readout",
                    text: "CT",
                    data: {
                      water_hu: waterHu,
                      air_hu: airHu,
                      water_hu_alert: ctAlert,
                      air_hu_alert: ctAlert,
                      under_kv: false,
                      over_kv: false,
                      kv_valid: true,
                      ct_pass: !ctAlert,
                    },
                  },
                ],
              },
              {
                index: 2,
                name: "measure_mri_b0_shim_homogeneity",
                label: "MRI B0",
                params: { echo_ms: 20.0 },
                clock_minutes: 3,
                events: [
                  {
                    kind: "readout",
                    text: "MRI B0",
                    data: {
                      fwhm_hz: fwhmHz,
                      distortion_mm: distMm,
                      fwhm_alert: b0Alert,
                      distortion_alert: b0Alert,
                      under_te: false,
                      over_te: false,
                      te_valid: true,
                      b0_pass: !b0Alert,
                    },
                  },
                ],
              },
              {
                index: 3,
                name: "measure_mri_rf_coil_snr",
                label: "MRI RF",
                params: { flip_deg: 60.0 },
                clock_minutes: 4,
                events: [
                  {
                    kind: "readout",
                    text: "MRI RF",
                    data: {
                      mri_snr: mriSnr,
                      uniformity_pct: unifPct,
                      snr_alert: rfAlert,
                      uniformity_alert: rfAlert,
                      under_flip: false,
                      over_flip: false,
                      flip_valid: true,
                      rf_pass: !rfAlert,
                    },
                  },
                ],
              },
              {
                index: 4,
                name: "acquire_ultrasound_coupling_scan",
                label: "US",
                params: { gain_db: 35.0 },
                clock_minutes: 5,
                events: [
                  {
                    kind: "readout",
                    text: "US",
                    data: {
                      echo_snr_db: usSnr,
                      penetration_cm: usPen,
                      interface_reflection_pct: usRefl,
                      snr_alert: usAlert,
                      penetration_alert: usAlert,
                      reflection_alert: usAlert,
                      under_gain: false,
                      over_gain: false,
                      gain_valid: true,
                      us_pass: !usAlert,
                    },
                  },
                ],
              },
            ],
          )}
        />,
      );

      const svg = await screen.findByRole("img", {
        name: "Synthetic CT, MRI B₀/RF & ultrasound phantom QA schematic",
      });
      expect(
        screen.getByText("Imaging Bench: PARKED SAFE"),
      ).toBeInTheDocument();
      for (const expectedText of expectedTexts) {
        expect(container.textContent).toContain(expectedText);
      }
      expect(
        svg.querySelector(
          '[fill="var(--legend-secondary)"], [stroke="var(--legend-secondary)"]',
        ),
      ).not.toBeNull();
      unmount();
    },
  );

  it("handles Wave 18 biomedical imaging partial checks and realistic out-of-window warning priority without false fault attribution", async () => {
    const partial = render(
      <BenchSchematic
        run={makeRun(
          "biomedical-imaging-phantom-ct-mri-snr-triage",
          [],
          [
            {
              index: 0,
              name: "inspect_phantom_alignment_and_temp",
              label: "Align",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Align",
                  data: { alignment_pass: true },
                },
              ],
            },
            {
              index: 1,
              name: "measure_mri_b0_shim_homogeneity",
              label: "B0",
              params: { echo_ms: 20.0 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "B0",
                  data: {
                    fwhm_hz: 11.5,
                    distortion_mm: 0.5,
                    fwhm_alert: false,
                    distortion_alert: false,
                    under_te: false,
                    over_te: false,
                    te_valid: true,
                    b0_pass: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    await screen.findByRole("img", {
      name: "Synthetic CT, MRI B₀/RF & ultrasound phantom QA schematic",
    });
    expect(
      screen.getByText("Align: PASS · CT HU: pending"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("MRI B₀: PASS · RF Coil: pending"),
    ).toBeInTheDocument();
    expect(screen.queryByText(/Align & CT HU: PASS/)).toBeNull();
    expect(screen.queryByText(/MRI B₀ & RF: PASS/)).toBeNull();
    partial.unmount();

    const outOfWindow = render(
      <BenchSchematic
        run={makeRun(
          "biomedical-imaging-phantom-ct-mri-snr-triage",
          [],
          [
            {
              index: 0,
              name: "acquire_ct_hu_linearity_scan",
              label: "CT",
              params: { tube_kv: 55.0 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "CT",
                  data: {
                    water_hu: 9.2,
                    air_hu: -1001.0,
                    water_hu_alert: true,
                    air_hu_alert: false,
                    under_kv: true,
                    over_kv: false,
                    kv_valid: false,
                    ct_pass: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "measure_mri_b0_shim_homogeneity",
              label: "B0",
              params: { echo_ms: 70.0 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "B0",
                  data: {
                    fwhm_hz: 34.0,
                    distortion_mm: 0.6,
                    fwhm_alert: true,
                    distortion_alert: false,
                    under_te: false,
                    over_te: true,
                    te_valid: false,
                    b0_pass: false,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "measure_mri_rf_coil_snr",
              label: "RF",
              params: { flip_deg: 5.0 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "RF",
                  data: {
                    mri_snr: 28.0,
                    uniformity_pct: 91.0,
                    snr_alert: true,
                    uniformity_alert: false,
                    under_flip: true,
                    over_flip: false,
                    flip_valid: false,
                    rf_pass: false,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "acquire_ultrasound_coupling_scan",
              label: "US",
              params: { gain_db: 8.0 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "US",
                  data: {
                    echo_snr_db: 15.8,
                    penetration_cm: 8.4,
                    interface_reflection_pct: 7.5,
                    snr_alert: true,
                    penetration_alert: true,
                    reflection_alert: false,
                    under_gain: true,
                    over_gain: false,
                    gain_valid: false,
                    us_pass: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const oowSvg = await screen.findByRole("img", {
      name: "Synthetic CT, MRI B₀/RF & ultrasound phantom QA schematic",
    });
    expect(screen.getByText("CT Scan: UNDER-KV (<80 kV)")).toBeInTheDocument();
    expect(screen.getByText("MRI B₀: HIGH TE (>40 ms)")).toBeInTheDocument();
    expect(
      screen.getByText("Ultrasound: UNDER-GAIN (<20 dB)"),
    ).toBeInTheDocument();
    expect(oowSvg.textContent).not.toContain("CT HU CAL DRIFT!");
    expect(oowSvg.textContent).not.toContain("B₀ SHIM INHOMOG!");
    expect(oowSvg.textContent).not.toContain("RF COIL LOW SNR!");
    expect(oowSvg.textContent).not.toContain("AIR-GAP COUPLING!");
    outOfWindow.unmount();
  });

  it("renders Wave 19 catalytic packed-bed schematic across neutral, nominal, fault, and out-of-window states without hidden-state leaks or var(--red)", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("catalytic-packed-bed-rtd-and-selectivity-triage", [])}
      />,
    );
    const neutralSvg = await screen.findByRole("img", {
      name: "Synthetic catalytic packed-bed RTD, pore-diffusion & selectivity schematic",
    });
    expect(screen.getByText("Inert Scope: Unverified")).toBeInTheDocument();
    expect(screen.getByText("ΔP & RTD Pulse: pending")).toBeInTheDocument();
    expect(
      screen.getByText("Conversion & Pellet η: pending"),
    ).toBeInTheDocument();
    expect(screen.getByText("BET & Dispersion: pending")).toBeInTheDocument();
    expect(
      screen.queryByText(
        /CHANNELING|PORE DIFFUSION|SINTERING|channeling-bypass/,
      ),
    ).toBeNull();
    expect(neutralSvg.querySelector('rect[fill="#ffffff"]')).toBeNull();
    expect(
      neutralSvg.querySelectorAll(
        'line[stroke="var(--paper)"][stroke-width="3.2"]',
      ),
    ).toHaveLength(4);
    const src = readFileSync(
      resolve(
        process.cwd(),
        "src/components/benchSchematics/wave19AnalyticalControlViews.tsx",
      ),
      "utf8",
    );
    expect(src.includes("var(--red)")).toBe(false);
    neutral.unmount();

    // Nominal PASS state
    const nominal = render(
      <BenchSchematic
        run={makeRun(
          "catalytic-packed-bed-rtd-and-selectivity-triage",
          [
            {
              title: "Synthetic catalytic packed-bed RTD & selectivity bench",
              rows: [
                [
                  "Inert tracer scope & containment",
                  "PARKED SAFE (inert carrier flushed, heater OFF, ΔP = 0.0 kPa)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "check_baseline_pressure_drop",
              label: "dP",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "dP",
                  data: {
                    dp_kpa: 28.4,
                    low_dp_alert: false,
                    high_dp_alert: false,
                    dp_pass: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "inject_inert_dye_rtd_pulse",
              label: "RTD",
              params: { flow_ml_min: 80 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "RTD",
                  data: {
                    peclet_number: 54.0,
                    bypass_fraction_pct: 2.1,
                    peclet_alert: false,
                    bypass_alert: false,
                    over_flow: false,
                    under_flow: false,
                    flow_valid: true,
                    rtd_pass: true,
                    rtd_curve: [
                      { theta: 0.0, e_theta: 0.0 },
                      { theta: 1.0, e_theta: 1.8 },
                      { theta: 2.0, e_theta: 0.05 },
                    ],
                  },
                },
              ],
            },
            {
              index: 2,
              name: "run_surrogate_conversion_selectivity_test",
              label: "Conv",
              params: { bed_temp_c: 75 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Conv",
                  data: {
                    conversion_pct: 86.2,
                    selectivity_pct: 92.8,
                    conversion_alert: false,
                    selectivity_alert: false,
                    over_temp: false,
                    under_temp: false,
                    temp_valid: true,
                    conv_pass: true,
                    axial_profile: [
                      {
                        z_frac: 0.0,
                        conversion_pct: 0.0,
                        selectivity_pct: 100.0,
                      },
                      {
                        z_frac: 1.0,
                        conversion_pct: 86.2,
                        selectivity_pct: 92.8,
                      },
                    ],
                  },
                },
              ],
            },
            {
              index: 3,
              name: "run_pellet_size_effectiveness_probe",
              label: "Pellet",
              params: { pellet_mm: 3.0 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "Pellet",
                  data: {
                    effectiveness_factor: 0.96,
                    weisz_prater: 0.18,
                    effectiveness_alert: false,
                    weisz_prater_alert: false,
                    over_pellet: false,
                    under_pellet: false,
                    pellet_valid: true,
                    pellet_pass: true,
                  },
                },
              ],
            },
            {
              index: 4,
              name: "measure_bet_dispersion_assay",
              label: "BET",
              params: {},
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "BET",
                  data: {
                    bet_area_m2_g: 196.0,
                    dispersion_pct: 42.5,
                    bet_alert: false,
                    dispersion_alert: false,
                    bet_pass: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    await screen.findByRole("img", {
      name: "Synthetic catalytic packed-bed RTD, pore-diffusion & selectivity schematic",
    });
    expect(
      screen.getByText("Reactor: PARKED SAFE (0 kPa)"),
    ).toBeInTheDocument();
    expect(screen.getByText("ΔP & RTD: PASS (Pe 54)")).toBeInTheDocument();
    expect(
      screen.getByText("Conv & Pellet η: PASS (η 0.96)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("BET & Dispersion: PASS (196 m²/g)"),
    ).toBeInTheDocument();
    nominal.unmount();

    // Fault state: channeling + pore-diffusion + sintering alerts
    const faulted = render(
      <BenchSchematic
        run={makeRun(
          "catalytic-packed-bed-rtd-and-selectivity-triage",
          [],
          [
            {
              index: 0,
              name: "check_baseline_pressure_drop",
              label: "dP",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "dP",
                  data: { dp_kpa: 8.2, low_dp_alert: true, dp_pass: false },
                },
              ],
            },
            {
              index: 1,
              name: "inject_inert_dye_rtd_pulse",
              label: "RTD",
              params: { flow_ml_min: 80 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "RTD",
                  data: {
                    peclet_number: 8.4,
                    bypass_fraction_pct: 33.5,
                    peclet_alert: true,
                    bypass_alert: true,
                    flow_valid: true,
                    rtd_pass: false,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "run_pellet_size_effectiveness_probe",
              label: "Pellet",
              params: { pellet_mm: 3.0 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Pellet",
                  data: {
                    effectiveness_factor: 0.42,
                    weisz_prater: 14.8,
                    effectiveness_alert: true,
                    weisz_prater_alert: true,
                    pellet_valid: true,
                    pellet_pass: false,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "measure_bet_dispersion_assay",
              label: "BET",
              params: {},
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "BET",
                  data: {
                    bet_area_m2_g: 62.0,
                    dispersion_pct: 10.5,
                    bet_alert: true,
                    dispersion_alert: true,
                    bet_pass: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const faultSvg = await screen.findByRole("img", {
      name: "Synthetic catalytic packed-bed RTD, pore-diffusion & selectivity schematic",
    });
    expect(
      screen.getByText("RTD: CHANNELING BYPASS (33.5% · Pe 8)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Pellet: PORE DIFFUSION (η 0.42 · Φ_WP 14.8)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Catalyst: SINTERING (62 m²/g · 11%)"),
    ).toBeInTheDocument();
    expect(
      faultSvg.querySelector(
        '[fill="var(--legend-secondary)"], [stroke="var(--legend-secondary)"]',
      ),
    ).not.toBeNull();
    faulted.unmount();

    // Out-of-window warning priority beats hardware fault alerts
    const oow = render(
      <BenchSchematic
        run={makeRun(
          "catalytic-packed-bed-rtd-and-selectivity-triage",
          [],
          [
            {
              index: 0,
              name: "inject_inert_dye_rtd_pulse",
              label: "RTD",
              params: { flow_ml_min: 220 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "RTD",
                  data: {
                    peclet_number: 14.0,
                    bypass_fraction_pct: 18.0,
                    peclet_alert: true,
                    bypass_alert: true,
                    over_flow: true,
                    under_flow: false,
                    flow_valid: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "run_pellet_size_effectiveness_probe",
              label: "Pellet",
              params: { pellet_mm: 7.5 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Pellet",
                  data: {
                    effectiveness_factor: 0.51,
                    weisz_prater: 10.2,
                    effectiveness_alert: true,
                    weisz_prater_alert: true,
                    over_pellet: true,
                    under_pellet: false,
                    pellet_valid: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const oowSvg = await screen.findByRole("img", {
      name: "Synthetic catalytic packed-bed RTD, pore-diffusion & selectivity schematic",
    });
    expect(
      screen.getByText("RTD Pulse: OVER-FLOW (>120 mL/min)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Pellet Probe: OVER-SIZE (>4.0 mm)"),
    ).toBeInTheDocument();
    expect(oowSvg.textContent).not.toContain("CHANNELING!");
    expect(oowSvg.textContent).not.toContain("PORE LIMITED!");
    oow.unmount();
  });

  it("renders Wave 19 ESI-TOF mass-spec schematic across neutral, nominal, fault, and out-of-window states without hidden-state leaks", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("mass-spec-esi-tuning-and-mass-calibration-triage", [])}
      />,
    );
    const neutralSvg = await screen.findByRole("img", {
      name: "Synthetic ESI-TOF mass calibration, matrix suppression & vacuum schematic",
    });
    expect(screen.getByText("ESI Interlocks: Unverified")).toBeInTheDocument();
    expect(screen.getByText("Vacuum & Detector: pending")).toBeInTheDocument();
    expect(screen.getByText("Mass Axis: pending")).toBeInTheDocument();
    expect(screen.getByText("Matrix & TOF R: pending")).toBeInTheDocument();
    expect(
      screen.queryByText(/MANIFOLD LEAK|DRIFT|ION SUPPRESSION|mass-axis-drift/),
    ).toBeNull();
    expect(
      neutralSvg.querySelectorAll(
        'line[stroke="var(--paper)"][stroke-width="3.2"]',
      ),
    ).toHaveLength(4);
    neutral.unmount();

    // Nominal PASS state
    const nominal = render(
      <BenchSchematic
        run={makeRun(
          "mass-spec-esi-tuning-and-mass-calibration-triage",
          [
            {
              title: "Synthetic ESI-TOF mass calibration & vacuum bench",
              rows: [
                [
                  "ESI HV interlock & calibrant scope",
                  "PARKED SAFE (ESI HV 0.0 kV, syringe stopped, turbo standby)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "read_vacuum_manifold_gauges",
              label: "Vac",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Vac",
                  data: {
                    foreline_mtorr: 24.0,
                    analyzer_utorr: 2.3,
                    vacuum_alert: false,
                    vacuum_pass: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "infuse_neat_calibrant_mass_axis",
              label: "Cal",
              params: { spray_kv: 3.5 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Cal",
                  data: {
                    mass_error_ppm: 1.1,
                    neat_tic_kcps: 810.0,
                    mass_error_alert: false,
                    neat_tic_alert: false,
                    kv_valid: true,
                    calibrant_pass: true,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "run_matrix_spike_suppression_test",
              label: "Sup",
              params: { flow_ul_min: 20 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Sup",
                  data: {
                    suppression_drop_pct: 12.0,
                    matrix_recovery_pct: 88.0,
                    suppression_alert: false,
                    flow_valid: true,
                    suppression_pass: true,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "measure_tof_resolving_power_and_tailing",
              label: "Res",
              params: { desolv_temp_c: 300 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "Res",
                  data: {
                    resolving_power: 29500,
                    peak_asymmetry: 1.07,
                    resolution_alert: false,
                    tailing_alert: false,
                    temp_valid: true,
                    resolution_pass: true,
                  },
                },
              ],
            },
            {
              index: 4,
              name: "verify_detector_linearity_and_baseline",
              label: "Det",
              params: {},
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "Det",
                  data: { detector_pass: true },
                },
              ],
            },
          ],
        )}
      />,
    );
    await screen.findByRole("img", {
      name: "Synthetic ESI-TOF mass calibration, matrix suppression & vacuum schematic",
    });
    expect(screen.getByText("ESI-TOF: PARKED SAFE (0 kV)")).toBeInTheDocument();
    expect(
      screen.getByText("Vacuum & Detector: PASS (2.3 µTorr)"),
    ).toBeInTheDocument();
    expect(screen.getByText("Mass Axis: PASS (+1.1 ppm)")).toBeInTheDocument();
    expect(
      screen.getByText("Matrix & TOF R: PASS (R 29500)"),
    ).toBeInTheDocument();
    nominal.unmount();

    // Fault state
    const faulted = render(
      <BenchSchematic
        run={makeRun(
          "mass-spec-esi-tuning-and-mass-calibration-triage",
          [],
          [
            {
              index: 0,
              name: "read_vacuum_manifold_gauges",
              label: "Vac",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Vac",
                  data: {
                    foreline_mtorr: 185.0,
                    analyzer_utorr: 64.5,
                    vacuum_alert: true,
                    vacuum_pass: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "infuse_neat_calibrant_mass_axis",
              label: "Cal",
              params: { spray_kv: 3.5 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Cal",
                  data: {
                    mass_error_ppm: 18.6,
                    neat_tic_kcps: 760.0,
                    mass_error_alert: true,
                    kv_valid: true,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "run_matrix_spike_suppression_test",
              label: "Sup",
              params: { flow_ul_min: 20 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Sup",
                  data: {
                    suppression_drop_pct: 78.5,
                    matrix_recovery_pct: 21.5,
                    suppression_alert: true,
                    flow_valid: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const faultSvg = await screen.findByRole("img", {
      name: "Synthetic ESI-TOF mass calibration, matrix suppression & vacuum schematic",
    });
    expect(
      screen.getByText("Vacuum: MANIFOLD LEAK (64.5 µTorr · 185 mTorr)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Mass Axis: DRIFT (+18.6 ppm)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("ESI: ION SUPPRESSION (79% drop)"),
    ).toBeInTheDocument();
    expect(
      faultSvg.querySelector(
        '[fill="var(--legend-secondary)"], [stroke="var(--legend-secondary)"]',
      ),
    ).not.toBeNull();
    faulted.unmount();

    // Out-of-window warning priority
    const oow = render(
      <BenchSchematic
        run={makeRun(
          "mass-spec-esi-tuning-and-mass-calibration-triage",
          [],
          [
            {
              index: 0,
              name: "infuse_neat_calibrant_mass_axis",
              label: "Cal",
              params: { spray_kv: 6.0 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Cal",
                  data: {
                    mass_error_ppm: 9.2,
                    neat_tic_kcps: 780.0,
                    mass_error_alert: true,
                    over_kv: true,
                    kv_valid: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "run_matrix_spike_suppression_test",
              label: "Sup",
              params: { flow_ul_min: 100 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Sup",
                  data: {
                    suppression_drop_pct: 79.0,
                    matrix_recovery_pct: 21.0,
                    suppression_alert: true,
                    over_flow: true,
                    flow_valid: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const oowSvg = await screen.findByRole("img", {
      name: "Synthetic ESI-TOF mass calibration, matrix suppression & vacuum schematic",
    });
    expect(
      screen.getByText("ESI Spray: OVER-KV (>4.2 kV)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("ESI Flow: OVER-FLOW (>40 µL/min)"),
    ).toBeInTheDocument();
    expect(oowSvg.textContent).not.toContain("MASS AXIS DRIFT!");
    expect(oowSvg.textContent).not.toContain("ION SUPPRESSION!");
    oow.unmount();
  });

  it("renders Wave 19 robotics Kalman/IMU & compliance schematic across neutral, nominal, fault, and out-of-window states without hidden-state leaks", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("robotics-kalman-imu-and-compliance-triage", [])}
      />,
    );
    const neutralSvg = await screen.findByRole("img", {
      name: "Synthetic 2-DOF robot Kalman NIS, encoder latency & compliance schematic",
    });
    expect(screen.getByText("E-Stop & Clamp: Unverified")).toBeInTheDocument();
    expect(screen.getByText("IMU & Kalman NIS: pending")).toBeInTheDocument();
    expect(screen.getByText("Encoder Latency: pending")).toBeInTheDocument();
    expect(screen.getByText("Contact & RMS: pending")).toBeInTheDocument();
    expect(
      screen.queryByText(
        /GYRO BIAS DRIFT|LATENCY LAG|STIFFNESS CHATTER|encoder-latency-lag/,
      ),
    ).toBeNull();
    expect(
      neutralSvg.querySelectorAll(
        'line[stroke="var(--paper)"][stroke-width="3.2"]',
      ),
    ).toHaveLength(4);
    neutral.unmount();

    // Nominal PASS state
    const nominal = render(
      <BenchSchematic
        run={makeRun(
          "robotics-kalman-imu-and-compliance-triage",
          [
            {
              title:
                "Synthetic 2-DOF robot Kalman estimator & compliance bench",
              rows: [
                [
                  "E-stop & torque clamp scope",
                  "PARKED SAFE (E-stop engaged, arm at home cradle, torque = 0.0 N·m)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "run_static_imu_gyro_bias_check",
              label: "IMU",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "IMU",
                  data: {
                    gyro_bias_deg_s: 0.04,
                    gyro_bias_alert: false,
                    imu_pass: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "run_kalman_innovation_nis_audit",
              label: "NIS",
              params: { sample_hz: 200 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "NIS",
                  data: {
                    mean_nis: 0.98,
                    mean_innov_deg: 0.03,
                    nis_alert: false,
                    bias_innov_alert: false,
                    rate_valid: true,
                    nis_pass: true,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "sweep_encoder_step_latency",
              label: "Enc",
              params: { step_deg: 20 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Enc",
                  data: {
                    encoder_latency_ms: 3.4,
                    phase_lag_deg: 6.2,
                    latency_alert: false,
                    phase_lag_alert: false,
                    step_valid: true,
                    latency_pass: true,
                    step_response: [
                      { t_ms: 0, cmd_deg: 0, enc_deg: 0 },
                      { t_ms: 100, cmd_deg: 20, enc_deg: 19.6 },
                    ],
                  },
                },
              ],
            },
            {
              index: 3,
              name: "probe_compliant_contact_force",
              label: "Contact",
              params: { stiffness_n_m: 300 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "Contact",
                  data: {
                    force_ripple_n: 0.34,
                    contact_damping_zeta: 0.74,
                    chatter_alert: false,
                    damping_alert: false,
                    stiffness_valid: true,
                    contact_pass: true,
                    force_trace: [
                      { t_ms: 0, force_n: 0 },
                      { t_ms: 100, force_n: 5.05 },
                    ],
                  },
                },
              ],
            },
            {
              index: 4,
              name: "audit_joint_tracking_rms_margin",
              label: "RMS",
              params: {},
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "RMS",
                  data: {
                    tracking_rms_deg: 0.28,
                    tracking_alert: false,
                    tracking_pass: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    await screen.findByRole("img", {
      name: "Synthetic 2-DOF robot Kalman NIS, encoder latency & compliance schematic",
    });
    expect(
      screen.getByText("2-DOF Arm: PARKED SAFE (0 N·m)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("IMU & Kalman NIS: PASS (NIS 0.98)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Encoder Latency: PASS (3.4 ms)"),
    ).toBeInTheDocument();
    expect(screen.getByText("Contact & RMS: PASS (0.28°)")).toBeInTheDocument();
    nominal.unmount();

    // Fault state
    const faulted = render(
      <BenchSchematic
        run={makeRun(
          "robotics-kalman-imu-and-compliance-triage",
          [],
          [
            {
              index: 0,
              name: "run_static_imu_gyro_bias_check",
              label: "IMU",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "IMU",
                  data: { gyro_bias_deg_s: 1.92, gyro_bias_alert: true },
                },
              ],
            },
            {
              index: 1,
              name: "run_kalman_innovation_nis_audit",
              label: "NIS",
              params: { sample_hz: 200 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "NIS",
                  data: {
                    mean_nis: 6.4,
                    mean_innov_deg: 1.85,
                    nis_alert: true,
                    bias_innov_alert: true,
                    rate_valid: true,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "sweep_encoder_step_latency",
              label: "Enc",
              params: { step_deg: 20 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Enc",
                  data: {
                    encoder_latency_ms: 46.0,
                    phase_lag_deg: 54.0,
                    latency_alert: true,
                    phase_lag_alert: true,
                    step_valid: true,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "probe_compliant_contact_force",
              label: "Contact",
              params: { stiffness_n_m: 300 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "Contact",
                  data: {
                    force_ripple_n: 5.1,
                    contact_damping_zeta: 0.09,
                    chatter_alert: true,
                    damping_alert: true,
                    stiffness_valid: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const faultSvg = await screen.findByRole("img", {
      name: "Synthetic 2-DOF robot Kalman NIS, encoder latency & compliance schematic",
    });
    expect(
      screen.getByText("IMU/KF: GYRO BIAS DRIFT (+1.92 °/s · NIS 6.4)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Encoder: LATENCY LAG (46.0 ms · 54°)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Contact: STIFFNESS CHATTER (5.10 N · ζ 0.09)"),
    ).toBeInTheDocument();
    expect(
      faultSvg.querySelector(
        '[fill="var(--legend-secondary)"], [stroke="var(--legend-secondary)"]',
      ),
    ).not.toBeNull();
    faulted.unmount();

    // Out-of-window warning priority
    const oow = render(
      <BenchSchematic
        run={makeRun(
          "robotics-kalman-imu-and-compliance-triage",
          [],
          [
            {
              index: 0,
              name: "run_kalman_innovation_nis_audit",
              label: "NIS",
              params: { sample_hz: 30 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "NIS",
                  data: {
                    mean_nis: 4.1,
                    mean_innov_deg: 0.04,
                    nis_alert: true,
                    under_rate: true,
                    rate_valid: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "sweep_encoder_step_latency",
              label: "Enc",
              params: { step_deg: 55 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Enc",
                  data: {
                    encoder_latency_ms: 21.0,
                    phase_lag_deg: 28.0,
                    latency_alert: true,
                    over_step: true,
                    step_valid: false,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "probe_compliant_contact_force",
              label: "Contact",
              params: { stiffness_n_m: 1000 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Contact",
                  data: {
                    force_ripple_n: 4.3,
                    contact_damping_zeta: 0.14,
                    chatter_alert: true,
                    over_stiffness: true,
                    stiffness_valid: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const oowSvg = await screen.findByRole("img", {
      name: "Synthetic 2-DOF robot Kalman NIS, encoder latency & compliance schematic",
    });
    expect(
      screen.getByText("Kalman Rate: UNDER-RATE (<100 Hz)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Step Sweep: OVER-STEP (>30°)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Contact Probe: OVER-STIFFNESS (>450 N/m)"),
    ).toBeInTheDocument();
    expect(oowSvg.textContent).not.toContain("BIAS DRIFT!");
    expect(oowSvg.textContent).not.toContain("LATENCY LAG!");
    expect(oowSvg.textContent).not.toContain("CONTACT CHATTER!");
    oow.unmount();
  });

  it("renders Wave 20 cryopreservation vitrification schematic across neutral, nominal, fault, and out-of-window states without hidden-state leaks or var(--red)", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("cryopreservation-vitrification-and-warming-triage", [])}
      />,
    );
    const neutralSvg = await screen.findByRole("img", {
      name: "Synthetic vitrification, warming rate & osmotic-shock schematic",
    });
    expect(screen.getByText("Cryo PPE: Unverified")).toBeInTheDocument();
    expect(screen.getByText("Dewar & Ice Audit: pending")).toBeInTheDocument();
    expect(screen.getByText("CPA & Dilution: pending")).toBeInTheDocument();
    expect(screen.getByText("Warming Rate: pending")).toBeInTheDocument();
    expect(
      screen.queryByText(
        /OSMOTIC SHOCK|DEVITRIFICATION|GRADIENT \/ ICE|subcritical-warming-devitrification/,
      ),
    ).toBeNull();
    expect(neutralSvg.querySelector('rect[fill="#ffffff"]')).toBeNull();
    expect(
      neutralSvg.querySelectorAll(
        'line[stroke="var(--paper)"][stroke-width="3.2"]',
      ),
    ).toHaveLength(5);
    const src = readFileSync(
      resolve(
        process.cwd(),
        "src/components/benchSchematics/wave20FrontierHardwareViews.tsx",
      ),
      "utf8",
    );
    expect(src.includes("var(--red)")).toBe(false);
    neutral.unmount();

    // Nominal PASS state
    const nominal = render(
      <BenchSchematic
        run={makeRun(
          "cryopreservation-vitrification-and-warming-triage",
          [
            {
              title: "Synthetic cryopreservation vitrification & warming bench",
              rows: [
                [
                  "Cryo PPE, O₂ monitor & scope",
                  "PARKED SAFE (dewar lid sealed, bath heater OFF, vapor hood purged)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "read_dewar_thermal_gradient",
              label: "Dewar",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Dewar",
                  data: {
                    upper_cane_temp_c: -172.0,
                    thermal_gradient_c: 6.4,
                    dewar_alert: false,
                    dewar_pass: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "run_cpa_equilibration_osmotic_probe",
              label: "CPA",
              params: { step_duration_min: 6.0 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "CPA",
                  data: {
                    min_volume_frac: 0.72,
                    cpa_permeation_pct: 95.4,
                    osmotic_alert: false,
                    duration_valid: true,
                    cpa_pass: true,
                    osmotic_volume_curve: [
                      { time_min: 0, rel_volume: 1.0 },
                      { time_min: 6, rel_volume: 0.72 },
                      { time_min: 12, rel_volume: 0.96 },
                    ],
                  },
                },
              ],
            },
            {
              index: 2,
              name: "run_vitrification_cooling_warming_sweep",
              label: "Warm",
              params: { warming_bath_c: 37.0 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Warm",
                  data: {
                    warming_rate_c_min: 3920,
                    devit_opacity_idx: 0.032,
                    warming_rate_alert: false,
                    devit_alert: false,
                    bath_valid: true,
                    warming_pass: true,
                    thermal_trace: [
                      { time_s: 0, temp_c: 20, opacity_idx: 0.02 },
                      { time_s: 15, temp_c: -185, opacity_idx: 0.02 },
                      { time_s: 34.5, temp_c: 35, opacity_idx: 0.03 },
                    ],
                  },
                },
              ],
            },
            {
              index: 3,
              name: "run_stepwise_cpa_dilution_recovery",
              label: "Dil",
              params: { dilution_steps: 4 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "Dil",
                  data: {
                    max_swell_frac: 1.14,
                    post_dilution_integrity_pct: 94.2,
                    swell_alert: false,
                    integrity_alert: false,
                    steps_valid: true,
                    dilution_pass: true,
                  },
                },
              ],
            },
            {
              index: 4,
              name: "audit_storage_vitreous_ice_nucleation",
              label: "Ice",
              params: {},
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "Ice",
                  data: {
                    ice_fraction_pct: 1.1,
                    clarity_pct: 97.4,
                    ice_alert: false,
                    clarity_pass: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    await screen.findByRole("img", {
      name: "Synthetic vitrification, warming rate & osmotic-shock schematic",
    });
    expect(screen.getByText("Vitrification: PARKED SAFE")).toBeInTheDocument();
    expect(screen.getByText("Dewar & Ice: PASS (-172 °C)")).toBeInTheDocument();
    expect(screen.getByText("CPA & Dilution: PASS (94%)")).toBeInTheDocument();
    expect(
      screen.getByText("Warming Rate: PASS (3920 °C/min)"),
    ).toBeInTheDocument();
    nominal.unmount();

    // Fault state
    const faulted = render(
      <BenchSchematic
        run={makeRun(
          "cryopreservation-vitrification-and-warming-triage",
          [],
          [
            {
              index: 0,
              name: "read_dewar_thermal_gradient",
              label: "Dewar",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Dewar",
                  data: {
                    upper_cane_temp_c: -115.0,
                    thermal_gradient_c: 68.0,
                    dewar_alert: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "run_cpa_equilibration_osmotic_probe",
              label: "CPA",
              params: { step_duration_min: 6.0 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "CPA",
                  data: {
                    min_volume_frac: 0.39,
                    cpa_permeation_pct: 68.0,
                    osmotic_alert: true,
                    duration_valid: true,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "run_vitrification_cooling_warming_sweep",
              label: "Warm",
              params: { warming_bath_c: 37.0 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Warm",
                  data: {
                    warming_rate_c_min: 960,
                    devit_opacity_idx: 0.64,
                    warming_rate_alert: true,
                    devit_alert: true,
                    bath_valid: true,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "run_stepwise_cpa_dilution_recovery",
              label: "Dil",
              params: { dilution_steps: 4 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "Dil",
                  data: {
                    max_swell_frac: 1.66,
                    post_dilution_integrity_pct: 58.0,
                    swell_alert: true,
                    integrity_alert: true,
                    steps_valid: true,
                  },
                },
              ],
            },
            {
              index: 4,
              name: "audit_storage_vitreous_ice_nucleation",
              label: "Ice",
              params: {},
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "Ice",
                  data: {
                    ice_fraction_pct: 34.2,
                    clarity_pct: 61.5,
                    ice_alert: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const faultSvg = await screen.findByRole("img", {
      name: "Synthetic vitrification, warming rate & osmotic-shock schematic",
    });
    expect(
      screen.getByText("Dewar: GRADIENT / ICE (-115 °C · 34.2% ice)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("CPA: OSMOTIC SHOCK (Vmin 0.39 · Vmax 1.66)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Warming: DEVITRIFICATION (960 °C/min · op 0.64)"),
    ).toBeInTheDocument();
    expect(
      faultSvg.querySelector(
        '[fill="var(--legend-secondary)"], [stroke="var(--legend-secondary)"]',
      ),
    ).not.toBeNull();
    faulted.unmount();

    // Out-of-window warning priority
    const oow = render(
      <BenchSchematic
        run={makeRun(
          "cryopreservation-vitrification-and-warming-triage",
          [],
          [
            {
              index: 0,
              name: "run_cpa_equilibration_osmotic_probe",
              label: "CPA",
              params: { step_duration_min: 1.5 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "CPA",
                  data: {
                    min_volume_frac: 0.48,
                    cpa_permeation_pct: 62.0,
                    osmotic_alert: true,
                    under_duration: true,
                    duration_valid: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "run_vitrification_cooling_warming_sweep",
              label: "Warm",
              params: { warming_bath_c: 22.0 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Warm",
                  data: {
                    warming_rate_c_min: 1100,
                    devit_opacity_idx: 0.58,
                    warming_rate_alert: true,
                    devit_alert: true,
                    under_bath: true,
                    bath_valid: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const oowSvg = await screen.findByRole("img", {
      name: "Synthetic vitrification, warming rate & osmotic-shock schematic",
    });
    expect(
      screen.getByText("CPA Probe: UNDER-DURATION (<4 min)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Warming Bath: UNDER-TEMP (<35 °C)"),
    ).toBeInTheDocument();
    expect(oowSvg.textContent).not.toContain("OSMOTIC SHOCK!");
    expect(oowSvg.textContent).not.toContain("DEVITRIFICATION!");
    oow.unmount();
  });

  it("renders Wave 20 UHV/RGA/cryostat schematic across neutral, nominal, fault, and out-of-window states without hidden-state leaks", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("uhv-pumpdown-rga-leak-and-cryostat-triage", [])}
      />,
    );
    const neutralSvg = await screen.findByRole("img", {
      name: "Synthetic UHV pumpdown, RGA spectrum & cryostat MLI schematic",
    });
    expect(screen.getByText("UHV Interlocks: Unverified")).toBeInTheDocument();
    expect(screen.getByText("UHV & Bakeout: pending")).toBeInTheDocument();
    expect(screen.getByText("RGA & RoR: pending")).toBeInTheDocument();
    expect(screen.getByText("Cryostat MLI: pending")).toBeInTheDocument();
    expect(
      screen.queryByText(
        /REAL AIR LEAK|VIRTUAL LEAK|MLI SHORT|trapped-bolt-virtual-leak/,
      ),
    ).toBeNull();
    expect(
      neutralSvg.querySelectorAll(
        'line[stroke="var(--paper)"][stroke-width="3.2"]',
      ),
    ).toHaveLength(4);
    neutral.unmount();

    // Nominal PASS state
    const nominal = render(
      <BenchSchematic
        run={makeRun(
          "uhv-pumpdown-rga-leak-and-cryostat-triage",
          [
            {
              title: "Synthetic UHV pumpdown, RGA & cryostat bench",
              rows: [
                [
                  "UHV interlocks & cryostat scope",
                  "PARKED SAFE (RGA filament OFF, gate valves isolated, cryostat relief clear)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "run_roughing_turbo_crossover",
              label: "Cross",
              params: { crossover_mtorr: 30 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Cross",
                  data: {
                    base_pressure_ntorr: 2.1,
                    pressure_alert: false,
                    crossover_valid: true,
                    crossover_pass: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "scan_rga_residual_gas_spectrum",
              label: "RGA",
              params: { ionizer_ev: 70 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "RGA",
                  data: {
                    he_mz4_ntorr: 0.2,
                    n2_mz28_ntorr: 0.8,
                    o2_mz32_ntorr: 0.2,
                    real_leak_alert: false,
                    virtual_leak_alert: false,
                    ev_valid: true,
                    rga_pass: true,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "run_chamber_bakeout_ramp",
              label: "Bake",
              params: { bakeout_temp_c: 130 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Bake",
                  data: {
                    bakeout_alert: false,
                    temp_valid: true,
                    bakeout_pass: true,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "audit_cryostat_mli_thermal_shield",
              label: "Cryo",
              params: {},
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "Cryo",
                  data: {
                    shield_temp_k: 77.4,
                    parasitic_heat_mw: 168.0,
                    boiloff_l_hr: 0.12,
                    cryostat_alert: false,
                    cryostat_pass: true,
                  },
                },
              ],
            },
            {
              index: 4,
              name: "run_isolation_rate_of_rise_test",
              label: "RoR",
              params: {},
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "RoR",
                  data: {
                    ror_ntorr_min: 0.8,
                    ror_alert: false,
                    ror_pass: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    await screen.findByRole("img", {
      name: "Synthetic UHV pumpdown, RGA spectrum & cryostat MLI schematic",
    });
    expect(screen.getByText("UHV Bench: PARKED SAFE")).toBeInTheDocument();
    expect(
      screen.getByText("UHV & Bakeout: PASS (2.1 nTorr)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("RGA & RoR: PASS (0.8 nTorr/m)"),
    ).toBeInTheDocument();
    expect(screen.getByText("Cryostat MLI: PASS (77.4 K)")).toBeInTheDocument();
    nominal.unmount();

    // Fault state
    const faulted = render(
      <BenchSchematic
        run={makeRun(
          "uhv-pumpdown-rga-leak-and-cryostat-triage",
          [],
          [
            {
              index: 0,
              name: "run_roughing_turbo_crossover",
              label: "Cross",
              params: { crossover_mtorr: 30 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Cross",
                  data: {
                    base_pressure_ntorr: 74.0,
                    pressure_alert: true,
                    crossover_valid: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "scan_rga_residual_gas_spectrum",
              label: "RGA",
              params: { ionizer_ev: 70 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "RGA",
                  data: {
                    he_mz4_ntorr: 31.2,
                    n2_mz28_ntorr: 44.0,
                    o2_mz32_ntorr: 11.1,
                    real_leak_alert: true,
                    virtual_leak_alert: false,
                    ev_valid: true,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "audit_cryostat_mli_thermal_shield",
              label: "Cryo",
              params: {},
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Cryo",
                  data: {
                    shield_temp_k: 124.0,
                    parasitic_heat_mw: 1180.0,
                    boiloff_l_hr: 0.96,
                    cryostat_alert: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const faultSvg = await screen.findByRole("img", {
      name: "Synthetic UHV pumpdown, RGA spectrum & cryostat MLI schematic",
    });
    expect(
      screen.getByText("UHV Pressure: HIGH BASE (74.0 nTorr)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("RGA: REAL AIR LEAK (He 31.2 · O₂ 11.1)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Cryostat: MLI SHORT (124 K · 0.96 L/h)"),
    ).toBeInTheDocument();
    expect(
      faultSvg.querySelector(
        '[fill="var(--legend-secondary)"], [stroke="var(--legend-secondary)"]',
      ),
    ).not.toBeNull();
    faulted.unmount();

    // Out-of-window warning priority
    const oow = render(
      <BenchSchematic
        run={makeRun(
          "uhv-pumpdown-rga-leak-and-cryostat-triage",
          [],
          [
            {
              index: 0,
              name: "run_roughing_turbo_crossover",
              label: "Cross",
              params: { crossover_mtorr: 250 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Cross",
                  data: {
                    base_pressure_ntorr: 58.0,
                    pressure_alert: true,
                    over_crossover: true,
                    crossover_valid: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "scan_rga_residual_gas_spectrum",
              label: "RGA",
              params: { ionizer_ev: 120 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "RGA",
                  data: {
                    he_mz4_ntorr: 0.3,
                    n2_mz28_ntorr: 22.0,
                    o2_mz32_ntorr: 0.2,
                    virtual_leak_alert: true,
                    over_ev: true,
                    ev_valid: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const oowSvg = await screen.findByRole("img", {
      name: "Synthetic UHV pumpdown, RGA spectrum & cryostat MLI schematic",
    });
    expect(
      screen.getByText("Crossover: OVER-PRESSURE (>80 mTorr)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("RGA Ionizer: OVER-EV (>90 eV)"),
    ).toBeInTheDocument();
    expect(oowSvg.textContent).not.toContain("HIGH BASE P!");
    expect(oowSvg.textContent).not.toContain("VIRTUAL LEAK!");
    oow.unmount();
  });

  it("renders Wave 20 RF VNA S11 & enclosure EMI schematic across neutral, nominal, fault, and out-of-window states without hidden-state leaks", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("rf-vna-s11-matching-and-emi-triage", [])}
      />,
    );
    const neutralSvg = await screen.findByRole("img", {
      name: "Synthetic RF VNA SOLT, S₁₁ stub match & enclosure EMI schematic",
    });
    expect(screen.getByText("ESD & 0 dBm Cap: Unverified")).toBeInTheDocument();
    expect(screen.getByText("SOLT & De-Embed: pending")).toBeInTheDocument();
    expect(screen.getByText("S₁₁ & Smith Z: pending")).toBeInTheDocument();
    expect(screen.getByText("Enclosure EMI: pending")).toBeInTheDocument();
    expect(
      screen.queryByText(
        /CAL PLANE DRIFT|STUB MISMATCH|GROUND-LOOP EMI|vna-calibration-plane-drift/,
      ),
    ).toBeNull();
    expect(
      neutralSvg.querySelectorAll(
        'line[stroke="var(--paper)"][stroke-width="3.2"]',
      ),
    ).toHaveLength(5);
    neutral.unmount();

    // Nominal PASS state
    const nominal = render(
      <BenchSchematic
        run={makeRun(
          "rf-vna-s11-matching-and-emi-triage",
          [
            {
              title: "Synthetic RF VNA S₁₁ matching & EMI bench",
              rows: [
                [
                  "ESD strap, RF power cap & scope",
                  "PARKED SAFE (VNA RF source OFF, SMA dust caps fitted, ESD safe)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "verify_vna_solt_cal_plane",
              label: "SOLT",
              params: { source_power_dbm: -10 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "SOLT",
                  data: {
                    load_s11_db: -41.0,
                    phase_error_deg: 0.72,
                    solt_alert: false,
                    power_valid: true,
                    solt_pass: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "sweep_s11_vswr_stub_match",
              label: "S11",
              params: { stub_offset_mm: 12.5 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "S11",
                  data: {
                    min_s11_db: -22.4,
                    vswr: 1.16,
                    mismatch_alert: false,
                    stub_valid: true,
                    s11_pass: true,
                    s11_sweep: [
                      { freq_ghz: 2.0, s11_db: -3.2 },
                      { freq_ghz: 2.4, s11_db: -22.4 },
                      { freq_ghz: 2.92, s11_db: -3.0 },
                    ],
                  },
                },
              ],
            },
            {
              index: 2,
              name: "measure_coax_fixture_deembed",
              label: "Deembed",
              params: { if_bw_hz: 300 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Deembed",
                  data: {
                    deembed_residual_db: 0.08,
                    deembed_alert: false,
                    ifbw_valid: true,
                    deembed_pass: true,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "scan_enclosure_emi_ground_loop",
              label: "EMI",
              params: {},
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "EMI",
                  data: {
                    noise_floor_dbm: -94.0,
                    peak_spur_dbm: -86.0,
                    emi_alert: false,
                    emi_pass: true,
                    emi_spectrum: [
                      { freq_mhz: 10, level_dbm: -94.0 },
                      { freq_mhz: 120, level_dbm: -86.0 },
                      { freq_mhz: 240, level_dbm: -93.5 },
                    ],
                  },
                },
              ],
            },
            {
              index: 4,
              name: "audit_smith_impedance_margin",
              label: "Smith",
              params: {},
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "Smith",
                  data: {
                    z_error_ohm: 3.2,
                    impedance_alert: false,
                    impedance_pass: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    await screen.findByRole("img", {
      name: "Synthetic RF VNA SOLT, S₁₁ stub match & enclosure EMI schematic",
    });
    expect(screen.getByText("VNA Bench: PARKED SAFE")).toBeInTheDocument();
    expect(
      screen.getByText("SOLT & De-Embed: PASS (-41 dB)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("S₁₁ & Smith Z: PASS (-22.4 dB)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Enclosure EMI: PASS (-94 dBm)"),
    ).toBeInTheDocument();
    nominal.unmount();

    // Fault state
    const faulted = render(
      <BenchSchematic
        run={makeRun(
          "rf-vna-s11-matching-and-emi-triage",
          [],
          [
            {
              index: 0,
              name: "verify_vna_solt_cal_plane",
              label: "SOLT",
              params: { source_power_dbm: -10 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "SOLT",
                  data: {
                    load_s11_db: -21.5,
                    phase_error_deg: 13.4,
                    solt_alert: true,
                    power_valid: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "sweep_s11_vswr_stub_match",
              label: "S11",
              params: { stub_offset_mm: 12.5 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "S11",
                  data: {
                    min_s11_db: -5.8,
                    vswr: 3.12,
                    mismatch_alert: true,
                    stub_valid: true,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "measure_coax_fixture_deembed",
              label: "Deembed",
              params: { if_bw_hz: 300 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Deembed",
                  data: {
                    deembed_residual_db: 1.08,
                    deembed_alert: true,
                    ifbw_valid: true,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "scan_enclosure_emi_ground_loop",
              label: "EMI",
              params: {},
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "EMI",
                  data: {
                    noise_floor_dbm: -76.0,
                    peak_spur_dbm: -48.0,
                    emi_alert: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const faultSvg = await screen.findByRole("img", {
      name: "Synthetic RF VNA SOLT, S₁₁ stub match & enclosure EMI schematic",
    });
    expect(
      screen.getByText("VNA: CAL PLANE DRIFT (-21.5 dB · 1.08 dB)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("DUT: STUB MISMATCH (-5.8 dB · VSWR 3.12)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Enclosure: GROUND-LOOP EMI (-48 dBm)"),
    ).toBeInTheDocument();
    expect(
      faultSvg.querySelector(
        '[fill="var(--legend-secondary)"], [stroke="var(--legend-secondary)"]',
      ),
    ).not.toBeNull();
    faulted.unmount();

    // Out-of-window warning priority
    const oow = render(
      <BenchSchematic
        run={makeRun(
          "rf-vna-s11-matching-and-emi-triage",
          [],
          [
            {
              index: 0,
              name: "verify_vna_solt_cal_plane",
              label: "SOLT",
              params: { source_power_dbm: 12 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "SOLT",
                  data: {
                    load_s11_db: -23.0,
                    phase_error_deg: 8.5,
                    solt_alert: true,
                    over_power: true,
                    power_valid: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "sweep_s11_vswr_stub_match",
              label: "S11",
              params: { stub_offset_mm: 3.0 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "S11",
                  data: {
                    min_s11_db: -6.2,
                    vswr: 2.92,
                    mismatch_alert: true,
                    under_stub: true,
                    stub_valid: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const oowSvg = await screen.findByRole("img", {
      name: "Synthetic RF VNA SOLT, S₁₁ stub match & enclosure EMI schematic",
    });
    expect(
      screen.getByText("VNA Power: OVER-POWER (>0 dBm)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Stub Offset: UNDER-STUB (<8 mm)"),
    ).toBeInTheDocument();
    expect(oowSvg.textContent).not.toContain("STUB MISMATCH!");
    expect(oowSvg.textContent).not.toContain("DRIFT!");
    oow.unmount();
  });

  it("renders Wave 21 flow cytometry FACS schematic across neutral, nominal, fault, and out-of-window states without hidden-state leaks", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("flow-cytometry-facs-compensation-and-gating-triage", [])}
      />,
    );
    const neutralSvg = await screen.findByRole("img", {
      name: "Synthetic flow cytometry FACS compensation, gating & fluidics schematic",
    });
    expect(screen.getByText("FACS Safety: Unverified")).toBeInTheDocument();
    expect(screen.getByText("Sheath & Time: pending")).toBeInTheDocument();
    expect(screen.getByText("PMT & Comp: pending")).toBeInTheDocument();
    expect(screen.getByText("Singlet Gate: pending")).toBeInTheDocument();
    expect(
      screen.queryByText(
        /SPILLOVER|DETECTOR SATURATION|DOUBLET SWARM|MICROBUBBLE DRIFT|uncompensated-fitc-pe-spillover/,
      ),
    ).toBeNull();
    expect(
      neutralSvg.querySelectorAll(
        'line[stroke="var(--paper)"][stroke-width="3.2"]',
      ),
    ).toHaveLength(3);
    neutral.unmount();

    const nominal = render(
      <BenchSchematic
        run={makeRun(
          "flow-cytometry-facs-compensation-and-gating-triage",
          [
            {
              title: "Synthetic flow cytometry & FACS compensation bench",
              rows: [
                [
                  "FACS containment, laser & scope",
                  "PARKED SAFE (fluidics flushed, lasers shuttered, PMT HV OFF)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "check_sheath_fluidics_and_time_trace",
              label: "Sheath",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Sheath",
                  data: {
                    sheath_cv_pct: 0.72,
                    bubble_bursts: 0,
                    sheath_alert: false,
                    sheath_pass: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "run_cst_bead_qc_check",
              label: "Beads",
              params: { pmt_voltage_v: 500 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Beads",
                  data: {
                    bead_cv_pct: 1.9,
                    pmt_saturation_pct: 0.25,
                    pmt_sat_alert: false,
                    bead_cv_alert: false,
                    voltage_valid: true,
                    bead_qc_pass: true,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "run_single_stain_compensation_sweep",
              label: "Comp",
              params: { fitc_to_pe_comp_pct: 22 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Comp",
                  data: {
                    compensated_pe_median_mfi: 72.0,
                    spillover_residual_pct: 1.1,
                    spillover_alert: false,
                    comp_valid: true,
                    comp_pass: true,
                    histogram_bins: [
                      { bin_idx: 0, pe_decade: 1.2, count: 120 },
                      { bin_idx: 1, pe_decade: 1.8, count: 780 },
                      { bin_idx: 2, pe_decade: 2.4, count: 40 },
                    ],
                  },
                },
              ],
            },
            {
              index: 3,
              name: "acquire_gated_sample_events",
              label: "Acquire",
              params: { sample_flow_ul_min: 20 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "Acquire",
                  data: {
                    singlet_purity_pct: 95.8,
                    doublet_fraction_pct: 3.1,
                    target_gate_count: 4650,
                    doublet_alert: false,
                    flow_valid: true,
                    acquire_pass: true,
                    scatter_points: [
                      { fsc_a: 110, fsc_h: 108, fitc_log: 3.8, pe_log: 1.8 },
                      { fsc_a: 165, fsc_h: 162, fitc_log: 1.7, pe_log: 1.9 },
                    ],
                  },
                },
              ],
            },
            {
              index: 4,
              name: "audit_time_channel_and_gate_yield",
              label: "Audit",
              params: {},
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "Audit",
                  data: {
                    time_gate_cv_pct: 1.6,
                    yield_recovery_pct: 92.4,
                    time_audit_alert: false,
                    clipped_audit_alert: false,
                    audit_pass: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const nominalSvg = await screen.findByRole("img", {
      name: "Synthetic flow cytometry FACS compensation, gating & fluidics schematic",
    });
    expect(screen.getByText("FACS Bench: PARKED SAFE")).toBeInTheDocument();
    expect(screen.getByText("Sheath & Time: PASS (0.72%)")).toBeInTheDocument();
    expect(screen.getByText("PMT & Comp: PASS (72 MFI)")).toBeInTheDocument();
    expect(screen.getByText("Singlet Gate: PASS (95.8%)")).toBeInTheDocument();
    expect(
      nominalSvg.querySelectorAll(
        'line[stroke="var(--paper)"][stroke-width="3.2"]',
      ),
    ).toHaveLength(5);
    nominal.unmount();

    const spilloverOnly = render(
      <BenchSchematic
        run={makeRun(
          "flow-cytometry-facs-compensation-and-gating-triage",
          [
            {
              title: "Synthetic flow cytometry & FACS compensation bench",
              rows: [
                [
                  "FACS containment, laser & scope",
                  "PARKED SAFE (fluidics flushed, lasers shuttered, PMT HV OFF)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "check_sheath_fluidics_and_time_trace",
              label: "Sheath",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Sheath",
                  data: {
                    sheath_cv_pct: 0.72,
                    bubble_bursts: 0,
                    sheath_alert: false,
                    sheath_pass: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "run_cst_bead_qc_check",
              label: "Beads",
              params: { pmt_voltage_v: 500 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Beads",
                  data: {
                    bead_cv_pct: 1.9,
                    pmt_saturation_pct: 0.25,
                    pmt_sat_alert: false,
                    bead_cv_alert: false,
                    voltage_valid: true,
                    bead_qc_pass: true,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "run_single_stain_compensation_sweep",
              label: "Comp",
              params: { fitc_to_pe_comp_pct: 22 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Comp",
                  data: {
                    compensated_pe_median_mfi: 2140.0,
                    spillover_residual_pct: 24.2,
                    spillover_alert: true,
                    comp_valid: true,
                    comp_pass: false,
                    histogram_bins: [
                      { bin_idx: 0, pe_decade: 1.2, count: 60 },
                      { bin_idx: 1, pe_decade: 3.3, count: 810 },
                    ],
                  },
                },
              ],
            },
            {
              index: 3,
              name: "acquire_gated_sample_events",
              label: "Acquire",
              params: { sample_flow_ul_min: 20 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "Acquire",
                  data: {
                    singlet_purity_pct: 95.4,
                    doublet_fraction_pct: 3.2,
                    target_gate_count: 2890,
                    false_double_pos_pct: 24.5,
                    doublet_alert: false,
                    false_dp_alert: true,
                    flow_valid: true,
                    scatter_points: [
                      { fsc_a: 110, fsc_h: 108, fitc_log: 3.9, pe_log: 3.8 },
                      { fsc_a: 165, fsc_h: 161, fitc_log: 1.7, pe_log: 1.9 },
                    ],
                  },
                },
              ],
            },
            {
              index: 4,
              name: "audit_time_channel_and_gate_yield",
              label: "Audit",
              params: {},
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "Audit",
                  data: {
                    time_gate_cv_pct: 1.6,
                    yield_recovery_pct: 92.4,
                    time_audit_alert: false,
                    clipped_audit_alert: false,
                    audit_pass: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const spilloverSvg = await screen.findByRole("img", {
      name: "Synthetic flow cytometry FACS compensation, gating & fluidics schematic",
    });
    expect(screen.getByText("Sheath & Time: PASS (0.72%)")).toBeInTheDocument();
    expect(
      screen.getByText("Comp: FITC→PE SPILLOVER (2140 MFI · 24.2%)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Gate: SPILLOVER FALSE DP (24.5% false DP)"),
    ).toBeInTheDocument();
    expect(screen.getByText("SPILLOVER FALSE DP")).toBeInTheDocument();
    expect(screen.queryByText("Singlet Gate: pending")).toBeNull();
    expect(screen.queryByText(/Singlet Gate: PASS/)).toBeNull();
    expect(spilloverSvg.textContent).not.toContain("pending");
    expect(spilloverSvg.textContent).not.toContain("GATING OK");
    spilloverOnly.unmount();

    const faulted = render(
      <BenchSchematic
        run={makeRun(
          "flow-cytometry-facs-compensation-and-gating-triage",
          [],
          [
            {
              index: 0,
              name: "check_sheath_fluidics_and_time_trace",
              label: "Sheath",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Sheath",
                  data: {
                    sheath_cv_pct: 9.8,
                    bubble_bursts: 12,
                    sheath_alert: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "run_single_stain_compensation_sweep",
              label: "Comp",
              params: { fitc_to_pe_comp_pct: 22 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Comp",
                  data: {
                    compensated_pe_median_mfi: 2140.0,
                    spillover_residual_pct: 24.2,
                    spillover_alert: true,
                    comp_valid: true,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "acquire_gated_sample_events",
              label: "Acquire",
              params: { sample_flow_ul_min: 20 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Acquire",
                  data: {
                    singlet_purity_pct: 66.0,
                    doublet_fraction_pct: 31.0,
                    target_gate_count: 3120,
                    doublet_alert: true,
                    flow_valid: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const faultSvg = await screen.findByRole("img", {
      name: "Synthetic flow cytometry FACS compensation, gating & fluidics schematic",
    });
    expect(
      screen.getByText("Sheath: MICROBUBBLE DRIFT (CV 9.8% · 12 bursts)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Comp: FITC→PE SPILLOVER (2140 MFI · 24.2%)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Gate: DOUBLET SWARM (66% singlets · 31% dbl)"),
    ).toBeInTheDocument();
    expect(
      faultSvg.querySelector(
        '[fill="var(--legend-secondary)"], [stroke="var(--legend-secondary)"]',
      ),
    ).not.toBeNull();
    faulted.unmount();

    const oow = render(
      <BenchSchematic
        run={makeRun(
          "flow-cytometry-facs-compensation-and-gating-triage",
          [],
          [
            {
              index: 0,
              name: "run_cst_bead_qc_check",
              label: "Beads",
              params: { pmt_voltage_v: 780 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Beads",
                  data: {
                    pmt_saturation_pct: 28.0,
                    pmt_sat_alert: true,
                    over_voltage: true,
                    voltage_valid: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "acquire_gated_sample_events",
              label: "Acquire",
              params: { sample_flow_ul_min: 95 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Acquire",
                  data: {
                    singlet_purity_pct: 68.0,
                    doublet_fraction_pct: 29.0,
                    doublet_alert: true,
                    false_dp_alert: true,
                    over_flow: true,
                    flow_valid: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const oowSvg = await screen.findByRole("img", {
      name: "Synthetic flow cytometry FACS compensation, gating & fluidics schematic",
    });
    expect(
      screen.getByText("PMT Voltage: OVER-VOLTAGE (>620 V)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Sample Flow: OVER-FLOW (>35 µL/min)"),
    ).toBeInTheDocument();
    expect(oowSvg.textContent).not.toContain("DOUBLET SWARM!");
    expect(oowSvg.textContent).not.toContain("CLIPPED!");
    expect(oowSvg.textContent).not.toContain("SPILLOVER FALSE DP");
    expect(screen.queryByText(/SPILLOVER FALSE DP/)).toBeNull();
    oow.unmount();
  });

  it("renders Wave 21 hydrogel DLP bioprinter schematic across neutral, nominal, fault, and out-of-window states without hidden-state leaks", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("hydrogel-dlp-bioprinter-cure-depth-and-shear-triage", [])}
      />,
    );
    const neutralSvg = await screen.findByRole("img", {
      name: "Synthetic hydrogel DLP working curve, channel patency & shear schematic",
    });
    expect(screen.getByText("UV Interlock: Unverified")).toBeInTheDocument();
    expect(screen.getByText("UV & Cure Depth: pending")).toBeInTheDocument();
    expect(screen.getByText("Nozzle Shear: pending")).toBeInTheDocument();
    expect(screen.getByText("Surface O₂ Tack: pending")).toBeInTheDocument();
    expect(
      screen.queryByText(
        /OVERCURE|UNDEREXPOSED|SHEAR LYSIS|INHIBITION TACK|photoinitiator-overcure/,
      ),
    ).toBeNull();
    expect(
      neutralSvg.querySelectorAll(
        'line[stroke="var(--paper)"][stroke-width="3.2"]',
      ),
    ).toHaveLength(5);
    neutral.unmount();

    const nominal = render(
      <BenchSchematic
        run={makeRun(
          "hydrogel-dlp-bioprinter-cure-depth-and-shear-triage",
          [
            {
              title: "Synthetic hydrogel DLP bioprinter & shear bench",
              rows: [
                [
                  "405 nm UV interlock & biofab scope",
                  "PARKED SAFE (405 nm UV LED OFF, Z-stage raised, enclosure lid latched)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "measure_dlp_uv_irradiance",
              label: "UV",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "UV",
                  data: {
                    uv_irradiance_mw_cm2: 12.1,
                    irradiance_alert: false,
                    irradiance_pass: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "run_working_curve_cure_sweep",
              label: "WC",
              params: { layer_exposure_s: 6 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "WC",
                  data: {
                    delivered_dose_mj_cm2: 72.6,
                    dp_um: 87.0,
                    ec_mj_cm2: 14.2,
                    cure_depth_um: 141.0,
                    overcure_alert: false,
                    undercure_alert: false,
                    exposure_valid: true,
                    working_curve_pass: true,
                    working_curve_points: [
                      { dose_mj_cm2: 10.0, cure_depth_um: 0.0 },
                      { dose_mj_cm2: 70.0, cure_depth_um: 138.0 },
                      { dose_mj_cm2: 130.0, cure_depth_um: 192.0 },
                    ],
                  },
                },
              ],
            },
            {
              index: 2,
              name: "inspect_perfusable_channel_patency",
              label: "Patency",
              params: {},
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Patency",
                  data: {
                    channel_patency_pct: 94.5,
                    interlayer_adhesion_pct: 93.8,
                    occlusion_alert: false,
                    delamination_alert: false,
                    patency_pass: true,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "measure_nozzle_shear_viability",
              label: "Shear",
              params: { dispense_flow_ul_s: 10 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "Shear",
                  data: {
                    wall_shear_pa: 54.0,
                    viability_pct: 94.0,
                    shear_alert: false,
                    flow_valid: true,
                    shear_pass: true,
                  },
                },
              ],
            },
            {
              index: 4,
              name: "audit_surface_oxygen_inhibition",
              label: "O2",
              params: { headspace_purge_l_min: 2 },
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "O2",
                  data: {
                    surface_tack_index: 0.07,
                    headspace_o2_pct: 0.8,
                    tack_alert: false,
                    purge_valid: true,
                    oxygen_pass: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    await screen.findByRole("img", {
      name: "Synthetic hydrogel DLP working curve, channel patency & shear schematic",
    });
    expect(screen.getByText("DLP Printer: PARKED SAFE")).toBeInTheDocument();
    expect(
      screen.getByText("UV & Cure Depth: PASS (141 µm)"),
    ).toBeInTheDocument();
    expect(screen.getByText("Nozzle Shear: PASS (54 Pa)")).toBeInTheDocument();
    expect(
      screen.getByText("Surface O₂ Tack: PASS (0.07)"),
    ).toBeInTheDocument();
    nominal.unmount();

    const faulted = render(
      <BenchSchematic
        run={makeRun(
          "hydrogel-dlp-bioprinter-cure-depth-and-shear-triage",
          [],
          [
            {
              index: 0,
              name: "run_working_curve_cure_sweep",
              label: "WC",
              params: { layer_exposure_s: 6 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "WC",
                  data: {
                    delivered_dose_mj_cm2: 72.0,
                    dp_um: 262.0,
                    ec_mj_cm2: 14.0,
                    cure_depth_um: 398.0,
                    overcure_alert: true,
                    exposure_valid: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "inspect_perfusable_channel_patency",
              label: "Patency",
              params: {},
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Patency",
                  data: {
                    channel_patency_pct: 28.0,
                    occlusion_alert: true,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "measure_nozzle_shear_viability",
              label: "Shear",
              params: { dispense_flow_ul_s: 10 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "Shear",
                  data: {
                    wall_shear_pa: 342.0,
                    viability_pct: 58.0,
                    shear_alert: true,
                    flow_valid: true,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "audit_surface_oxygen_inhibition",
              label: "O2",
              params: { headspace_purge_l_min: 2 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "O2",
                  data: {
                    surface_tack_index: 0.72,
                    headspace_o2_pct: 18.4,
                    tack_alert: true,
                    purge_valid: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const faultSvg = await screen.findByRole("img", {
      name: "Synthetic hydrogel DLP working curve, channel patency & shear schematic",
    });
    expect(
      screen.getByText("Cure: OVERCURE OCCLUSION (398 µm · 28% pat)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Nozzle: SHEAR LYSIS (342 Pa · 58%)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Surface: O₂ INHIBITION TACK (tack 0.72 · 18.4% O₂)"),
    ).toBeInTheDocument();
    expect(
      faultSvg.querySelector(
        '[fill="var(--legend-secondary)"], [stroke="var(--legend-secondary)"]',
      ),
    ).not.toBeNull();
    faulted.unmount();

    const oow = render(
      <BenchSchematic
        run={makeRun(
          "hydrogel-dlp-bioprinter-cure-depth-and-shear-triage",
          [],
          [
            {
              index: 0,
              name: "run_working_curve_cure_sweep",
              label: "WC",
              params: { layer_exposure_s: 13 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "WC",
                  data: {
                    cure_depth_um: 230.0,
                    overcure_alert: true,
                    over_exposure: true,
                    exposure_valid: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "measure_nozzle_shear_viability",
              label: "Shear",
              params: { dispense_flow_ul_s: 32 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Shear",
                  data: {
                    wall_shear_pa: 215.0,
                    shear_alert: true,
                    over_flow: true,
                    flow_valid: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const oowSvg = await screen.findByRole("img", {
      name: "Synthetic hydrogel DLP working curve, channel patency & shear schematic",
    });
    expect(
      screen.getByText("Layer Exposure: OVER-EXPOSURE (>7 s)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Dispense Flow: OVER-FLOW (>14 µL/s)"),
    ).toBeInTheDocument();
    expect(oowSvg.textContent).not.toContain("OVERCURE!");
    expect(oowSvg.textContent).not.toContain("SHEAR LYSIS!");
    oow.unmount();
  });

  it("renders Wave 21 RTOS CAN bus & watchdog schematic across neutral, nominal, fault, and out-of-window states without hidden-state leaks", async () => {
    const neutral = render(
      <BenchSchematic
        run={makeRun("rtos-can-bus-watchdog-and-jitter-triage", [])}
      />,
    );
    const neutralSvg = await screen.findByRole("img", {
      name: "Synthetic RTOS jitter, CAN bus termination & watchdog schematic",
    });
    expect(screen.getByText("HIL Safety: Unverified")).toBeInTheDocument();
    expect(screen.getByText("CAN Bus & R_bus: pending")).toBeInTheDocument();
    expect(screen.getByText("RTOS & Watchdog: pending")).toBeInTheDocument();
    expect(screen.getByText("DMA Ring: pending")).toBeInTheDocument();
    expect(
      screen.queryByText(
        /PRIORITY INVERSION|MISSING 120|WATCHDOG STARVATION|RING OVERRUN|unbounded-priority-inversion/,
      ),
    ).toBeNull();
    expect(
      neutralSvg.querySelectorAll(
        'line[stroke="var(--paper)"][stroke-width="3.2"]',
      ),
    ).toHaveLength(5);
    expect(neutralSvg.textContent).toContain(
      "WD pending · miss pending · drops pending",
    );
    expect(neutralSvg.textContent).not.toContain("0 miss");
    const rtosLeftTicks = Array.from(
      neutralSvg.querySelectorAll('text[x="42"]'),
    ).map((el) => el.textContent);
    expect(rtosLeftTicks).not.toContain("100");
    neutral.unmount();

    const nominal = render(
      <BenchSchematic
        run={makeRun(
          "rtos-can-bus-watchdog-and-jitter-triage",
          [
            {
              title: "Synthetic RTOS, CAN bus & watchdog HIL bench",
              rows: [
                [
                  "HIL supply, CAN isolation & scope",
                  "PARKED SAFE (CAN drivers disabled, HIL stimulus halted, actuators locked out)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "measure_can_bus_termination_ohms",
              label: "CAN R",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "CAN R",
                  data: {
                    bus_resistance_ohm: 60.2,
                    termination_alert: false,
                    termination_pass: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "capture_rtos_jitter_and_isr_trace",
              label: "Trace",
              params: { tick_period_us: 1000 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Trace",
                  data: {
                    response_time_r1_us: 238.0,
                    jitter_us: 22.0,
                    isr_duration_us: 31.0,
                    priority_inversion_alert: false,
                    isr_alert: false,
                    tick_valid: true,
                    trace_pass: true,
                    trace_bins: [
                      { slot_ms: 0, response_us: 225, isr_us: 26 },
                      { slot_ms: 12, response_us: 238, isr_us: 31 },
                      { slot_ms: 23, response_us: 224, isr_us: 25 },
                    ],
                  },
                },
              ],
            },
            {
              index: 2,
              name: "sweep_can_bus_error_frames",
              label: "CAN",
              params: { can_bitrate_kbps: 500 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "CAN",
                  data: {
                    can_error_frame_rate_pct: 0.04,
                    can_error_alert: false,
                    bitrate_valid: true,
                    can_pass: true,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "probe_watchdog_kick_margin",
              label: "WD",
              params: { watchdog_window_ms: 20 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "WD",
                  data: {
                    watchdog_margin_pct: 52.0,
                    missed_kicks: 0,
                    watchdog_alert: false,
                    watchdog_valid: true,
                    watchdog_pass: true,
                  },
                },
              ],
            },
            {
              index: 4,
              name: "audit_dma_ring_buffer_watermark",
              label: "DMA",
              params: { burst_frames: 32 },
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "DMA",
                  data: {
                    ring_watermark_pct: 42.0,
                    dropped_frames: 0,
                    dma_alert: false,
                    burst_valid: true,
                    dma_pass: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const nominalSvg = await screen.findByRole("img", {
      name: "Synthetic RTOS jitter, CAN bus termination & watchdog schematic",
    });
    expect(screen.getByText("HIL Bench: PARKED SAFE")).toBeInTheDocument();
    expect(
      screen.getByText("CAN Bus & R_bus: PASS (60.2 Ω)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("RTOS & Watchdog: PASS (238 µs)"),
    ).toBeInTheDocument();
    expect(screen.getByText("DMA Ring: PASS (42%)")).toBeInTheDocument();
    expect(nominalSvg.textContent).toContain("WD 52% · 0 miss · 0 drops");
    nominal.unmount();

    const faulted = render(
      <BenchSchematic
        run={makeRun(
          "rtos-can-bus-watchdog-and-jitter-triage",
          [],
          [
            {
              index: 0,
              name: "measure_can_bus_termination_ohms",
              label: "CAN R",
              params: {},
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "CAN R",
                  data: {
                    bus_resistance_ohm: 120.4,
                    termination_alert: true,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "capture_rtos_jitter_and_isr_trace",
              label: "Trace",
              params: { tick_period_us: 1000 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "Trace",
                  data: {
                    response_time_r1_us: 1320.0,
                    jitter_us: 840.0,
                    isr_duration_us: 32.0,
                    priority_inversion_alert: true,
                    isr_alert: false,
                    tick_valid: true,
                  },
                },
              ],
            },
            {
              index: 2,
              name: "sweep_can_bus_error_frames",
              label: "CAN",
              params: { can_bitrate_kbps: 500 },
              clock_minutes: 3,
              events: [
                {
                  kind: "readout",
                  text: "CAN",
                  data: {
                    can_error_frame_rate_pct: 12.4,
                    can_error_alert: true,
                    bitrate_valid: true,
                  },
                },
              ],
            },
            {
              index: 3,
              name: "audit_dma_ring_buffer_watermark",
              label: "DMA",
              params: { burst_frames: 32 },
              clock_minutes: 4,
              events: [
                {
                  kind: "readout",
                  text: "DMA",
                  data: {
                    ring_watermark_pct: 99.0,
                    dropped_frames: 34,
                    dma_alert: true,
                    burst_valid: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const faultSvg = await screen.findByRole("img", {
      name: "Synthetic RTOS jitter, CAN bus termination & watchdog schematic",
    });
    expect(
      screen.getByText("CAN: MISSING 120 Ω TERM (120 Ω · 12.4% err)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("RTOS: PRIORITY INVERSION (R₁ 1320 µs · jit 840)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("DMA: RING OVERRUN (99% · 34 drops)"),
    ).toBeInTheDocument();
    expect(
      faultSvg.querySelector(
        '[fill="var(--legend-secondary)"], [stroke="var(--legend-secondary)"]',
      ),
    ).not.toBeNull();
    faulted.unmount();

    const oow = render(
      <BenchSchematic
        run={makeRun(
          "rtos-can-bus-watchdog-and-jitter-triage",
          [],
          [
            {
              index: 0,
              name: "capture_rtos_jitter_and_isr_trace",
              label: "Trace",
              params: { tick_period_us: 250 },
              clock_minutes: 1,
              events: [
                {
                  kind: "readout",
                  text: "Trace",
                  data: {
                    response_time_r1_us: 790.0,
                    priority_inversion_alert: true,
                    under_tick: true,
                    tick_valid: false,
                  },
                },
              ],
            },
            {
              index: 1,
              name: "audit_dma_ring_buffer_watermark",
              label: "DMA",
              params: { burst_frames: 96 },
              clock_minutes: 2,
              events: [
                {
                  kind: "readout",
                  text: "DMA",
                  data: {
                    ring_watermark_pct: 98.0,
                    dropped_frames: 22,
                    dma_alert: true,
                    over_burst: true,
                    burst_valid: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    const oowSvg = await screen.findByRole("img", {
      name: "Synthetic RTOS jitter, CAN bus termination & watchdog schematic",
    });
    expect(
      screen.getByText("RTOS Tick: UNDER-TICK (<800 µs)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("DMA Burst: OVER-BURST (>48 frames)"),
    ).toBeInTheDocument();
    expect(oowSvg.textContent).not.toContain("PRIORITY INVERSION!");
    expect(oowSvg.textContent).not.toContain("DMA OVERRUN!");
    oow.unmount();
  });

  it("renders the protein purification SEC trace and SDS-PAGE dimer alert from visible log events", async () => {
    render(
      <BenchSchematic
        run={makeRun(
          "recombinant-protein-purification-and-sds-page-purity-triage",
          [
            {
              title: "Synthetic recombinant-protein purification bench",
              rows: [
                [
                  "BSL-1 containment & scope",
                  "VERIFIED (BSL-1 benign lysate, column pressure limits, non-operational sim)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "run_sds_page_and_densitometry",
              label: "Run SDS-PAGE",
              params: { acrylamide_pct: 12, dtt_mm: 100 },
              clock_minutes: 5,
              events: [
                {
                  kind: "readout",
                  text: "SDS-PAGE monomer 74.2%, dimer 22.4%",
                  data: {
                    acrylamide_pct: 12,
                    dtt_mm: 100,
                    dtt_valid: true,
                    monomer_purity_pct: 74.2,
                    dimer_pct: 22.4,
                    aggregate_pct: 1.2,
                    sds_alert: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(
      await screen.findByRole("img", {
        name: "Recombinant protein purification & SDS-PAGE schematic",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText("SDS-PAGE: dimer 22.4%")).toBeInTheDocument();
  });

  it("renders the CRISPR heteroduplex trace and low-editing badge from visible log events", async () => {
    render(
      <BenchSchematic
        run={makeRun(
          "crispr-rnp-electroporation-editing-efficiency-triage",
          [
            {
              title: "Synthetic CRISPR RNP editing bench",
              rows: [
                [
                  "BSL-1 containment & non-clinical scope",
                  "VERIFIED (BSL-1 benign cells, cuvette electrical safety, non-clinical sim)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "quantify_editing_by_ngs",
              label: "Quantify editing",
              params: { ngs_depth: 50000 },
              clock_minutes: 8,
              events: [
                {
                  kind: "readout",
                  text: "NGS editing 18.2% at 50000 reads",
                  data: {
                    editing_pct: 18.2,
                    ngs_depth: 50000,
                    depth_valid: true,
                    ngs_alert: true,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(
      await screen.findByRole("img", {
        name: "CRISPR RNP electroporation & editing schematic",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText("Editing: 18.2%")).toBeInTheDocument();
  });

  it("renders the CAR-T expansion curve and release out-of-specification alert from visible log events", async () => {
    render(
      <BenchSchematic
        run={makeRun(
          "car-t-cell-therapy-manufacturing-release-triage",
          [
            {
              title: "Synthetic CAR-T manufacturing awareness suite",
              rows: [
                [
                  "Scope, gowning & waste segregation",
                  "VERIFIED (non-operational scope, gowning, benign cells & model vector)",
                ],
              ],
            },
          ],
          [
            {
              index: 0,
              name: "run_release_awareness_panel",
              label: "Run release panel",
              params: {},
              clock_minutes: 12,
              events: [
                {
                  kind: "readout",
                  text: "Release panel sterility positive",
                  data: {
                    sterility_positive: true,
                    endotoxin_eu_ml: 1.8,
                    vector_copy_number: 2.4,
                    viability_pct: 88.0,
                    oos_fields: ["sterility"],
                    release_pass: false,
                  },
                },
              ],
            },
          ],
        )}
      />,
    );
    expect(
      await screen.findByRole("img", {
        name: "CAR-T manufacturing & release-awareness schematic",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText("Release: OOS (sterility)")).toBeInTheDocument();
    expect(
      screen.getByText("Sterility POSITIVE — hold batch."),
    ).toBeInTheDocument();
  });

  it("covers all catalog courses in benchCatalog.ts (including Wave 15–22 courses) and registers schematics for all 53 protocols", () => {
    expect(benchCategories.map((c) => c.id)).toContain("core-science");
    expect(benchCategories).toHaveLength(5);
    expect(benchCatalog).toHaveLength(53);

    for (const proto of benchCatalog) {
      expect(SCHEMATIC_PROTOCOLS.has(proto.id)).toBe(true);
    }

    const coursesDir = resolve(process.cwd(), "../content/courses");
    const courseIds = readdirSync(coursesDir, { withFileTypes: true })
      .filter(
        (entry) =>
          entry.isDirectory() &&
          existsSync(resolve(coursesDir, entry.name, "course.json")),
      )
      .map((entry) => {
        const meta = JSON.parse(
          readFileSync(resolve(coursesDir, entry.name, "course.json"), "utf8"),
        ) as { id: string };
        return meta.id;
      })
      .sort();

    expect(courseIds.length).toBeGreaterThanOrEqual(102);
    const unlinked = courseIds.filter(
      (id) => benchProtocolsForCourse(id).length === 0,
    );
    expect(unlinked).toEqual([]);

    for (const waveCourse of [
      "optics-photonics-microscopy",
      "microfluidics-lab-on-a-chip",
      "computational-biology-bioinformatics",
      "machine-learning-autonomous-science",
      "electrochemistry-batteries-energy-storage",
      "hvac-cleanrooms-environmental-control",
      "precision-manufacturing-open-hardware-fabrication",
      "synthetic-biology-genetic-circuits",
      "semiconductor-devices-photonics-microfabrication",
      "water-resources-closed-loop-environmental-engineering",
      "protein-engineering-structural-bioinformatics",
      "computer-vision-perception-autonomous-robotics",
      "power-electronics-motor-drives-actuation",
      "biomedical-imaging-medical-physics-diagnostics",
      "chemical-reaction-engineering-catalysis-separations",
      "epigenetics-multiomics-aging-biomarkers",
      "cryobiology-biopreservation-low-temperature-biophysics",
      "mass-spectrometry-proteomics-bioanalytical-instrumentation",
      "optimal-control-state-estimation-robot-manipulation",
      "plasma-physics-fusion-vacuum-cryogenic-systems",
      "quantitative-neuroscience-neural-engineering",
      "algorithms-data-structures-scientific-software",
      "rf-microwave-electromagnetics-antennas",
      "computational-mechanics-fem-cfd-multiphysics",
      "systems-pharmacology-pkpd-drug-metabolism",
      "flow-cytometry-single-cell-spatial-omics",
      "operating-systems-realtime-distributed-lab-computing",
      "polymer-science-hydrogels-biofabrication-3d-printing",
    ]) {
      expect(benchProtocolsForCourse(waveCourse).length).toBeGreaterThanOrEqual(
        1,
      );
    }
  });

  it("enforces zero hardcoded hex colors, legacy fillFor/strokeFor helpers, and low-contrast tokens dynamically across all schematic modules", () => {
    const schematicsDir = resolve(
      process.cwd(),
      "src/components/benchSchematics",
    );
    const schematicFiles = readdirSync(schematicsDir)
      .filter((file) => /\.(?:ts|tsx)$/.test(file) && file !== "registry.ts")
      .sort();
    expect(schematicFiles.length).toBeGreaterThanOrEqual(17);
    const hexColorPattern = /#[0-9a-fA-F]{3,8}\b/g;
    const legacyHelperPattern = /\b(?:fillFor|strokeFor)\b/g;

    for (const file of schematicFiles) {
      const src = readFileSync(resolve(schematicsDir, file), "utf8");
      expect(src.match(hexColorPattern) ?? [], `${file} hex literals`).toEqual(
        [],
      );
      expect(
        src.match(legacyHelperPattern) ?? [],
        `${file} legacy fillFor/strokeFor`,
      ).toEqual([]);
      expect(src.includes("var(--red)"), `${file} avoids var(--red)`).toBe(
        false,
      );
      expect(
        src.includes("var(--warn-border)"),
        `${file} avoids low-contrast var(--warn-border)`,
      ).toBe(false);
    }

    const loaderSrc = readFileSync(
      resolve(process.cwd(), "src/components/BenchSchematic.tsx"),
      "utf8",
    );
    expect(loaderSrc.match(/\blazy\s*\(/g) ?? []).toEqual([]);
    const expectedGroupCount = new Set(
      Object.values(SCHEMATIC_GROUP_BY_PROTOCOL),
    ).size;
    expect((loaderSrc.match(/\bretryableLazy\s*\(/g) ?? []).length).toBe(
      expectedGroupCount,
    );
  });
});
