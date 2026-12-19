import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import type { BenchRun } from "../types";
import BenchSchematic from "./BenchSchematic";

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
  it("renders nothing for non-schematic protocols", () => {
    const { container } = render(
      <BenchSchematic
        run={makeRun("micropipette-gravimetric-verification", [])}
      />,
    );
    expect(container.firstChild).toBeNull();
  });

  it("renders shielding test bay with interlock fail and over-limit seam station from visible state", () => {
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
      screen.getByRole("img", {
        name: "Synthetic test-bay & perimeter survey schematic",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText(/4\.820 u\/h HIGH!/)).toBeInTheDocument();
    expect(screen.getByText("Interlock: FAIL")).toBeInTheDocument();
    expect(screen.getByText("Lock-out: APPLIED")).toBeInTheDocument();
  });

  it("renders op-amp bench oscilloscope ringing and PSU CC clamp from visible log events", () => {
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
      screen.getByRole("img", {
        name: "Synthetic electronics bench & oscilloscope schematic",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText("Scope: 2.4 MHz HF ringing!")).toBeInTheDocument();
  });

  it("renders a clean 1 kHz sine trace even when readout text mentions zero HF ringing", () => {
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
      screen.getByText("Scope: Clean 1 kHz (gain 10.04×)"),
    ).toBeInTheDocument();
    expect(screen.queryByText(/HF ringing!/)).toBeNull();
  });

  it("renders bioreactor DO gauge, sparger fouling alert, and kLa readout", () => {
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
      screen.getByRole("img", {
        name: "Synthetic stirred-tank bioreactor P&ID schematic",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText("46.5%")).toBeInTheDocument();
    expect(screen.getByText("16.40 1/h")).toBeInTheDocument();
    expect(
      screen.getByText("Sparger ΔP: 48.2 kPa (ELEVATED)"),
    ).toBeInTheDocument();
  });

  it("renders extrusion bioprinter lattice Pr and UV irradiance status", () => {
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
      screen.getByRole("img", {
        name: "Synthetic extrusion bioprinter & UV crosslink schematic",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText("Pore Pr = 0.780")).toBeInTheDocument();
    expect(screen.getByText("360 mJ/cm²")).toBeInTheDocument();
  });

  it("renders autonomous liquid-handler gantry, seal leak, and gravimetric strip chart", () => {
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
      screen.getByRole("img", {
        name: "Synthetic liquid-handler gantry & balance schematic",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText("Seal ΔP: 5.80 kPa (LEAK)")).toBeInTheDocument();
    expect(screen.getByText("2 recent dispense(s)")).toBeInTheDocument();
  });
});
