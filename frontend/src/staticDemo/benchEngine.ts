/**
 * Client-side deterministic bench-practice replay engine for static GitHub Pages demo mode.
 *
 * Includes faithful TypeScript ports of the three interactive visual protocols
 * (PipetteBench3D, AsepticBench3D, HemocytometerField) and a parameter-validated
 * interactive rehearsal engine backed by authentic exported initial panels for
 * all 44 remaining SVG-schematic protocols.
 */

import type {
  BenchAction,
  BenchActionSpec,
  BenchCheckpoint,
  BenchEvent,
  BenchParamValue,
  BenchProtocol,
  BenchRun,
} from "../types";

export interface StaticBenchProtocolBundle {
  schema_version: string;
  protocol: BenchProtocol;
  guided_steps: string[];
  parameters: Record<string, unknown>;
  parameter_specs: {
    name: string;
    label: string;
    value: unknown;
    unit: string;
  }[];
  checkpoints: {
    id: string;
    severity: "critical" | "major" | "minor";
    description: string;
    rationale: string;
    source: {
      kind: string;
      source_id?: string;
      location?: string;
      note?: string;
    };
  }[];
  initial_panels: { title: string; rows: [string, string][] }[];
  has_dedicated_engine: boolean;
}

export class BenchActionRejectedError extends Error {
  constructor(
    message: string,
    public readonly index?: number,
  ) {
    super(message);
    this.name = "BenchActionRejectedError";
  }
}

// Deterministic seeded PRNG (FNV-1a hash + Mulberry32)
class SeededRng {
  private state: number;

  constructor(seedText: string) {
    let h = 2166136261 >>> 0;
    for (let i = 0; i < seedText.length; i += 1) {
      h ^= seedText.charCodeAt(i);
      h = Math.imul(h, 16777619) >>> 0;
    }
    this.state = h || 1;
  }

  random(): number {
    this.state = (this.state + 0x6d2b79f5) >>> 0;
    let t = this.state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  }

  uniform(low: number, high: number): number {
    return low + (high - low) * this.random();
  }

  choice<T>(items: readonly T[]): T {
    return items[Math.floor(this.random() * items.length)];
  }

  gauss(mean = 0, std = 1): number {
    const u1 = Math.max(1e-12, this.random());
    const u2 = this.random();
    const z = Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2);
    return mean + z * std;
  }
}

function fmt(value: number): string {
  return Number(value.toPrecision(6)).toString();
}

function roundSig(value: number, digits: number): number {
  if (value === 0) return 0;
  const factor = Math.pow(
    10,
    digits - 1 - Math.floor(Math.log10(Math.abs(value))),
  );
  return Math.round(value * factor) / factor;
}

function checkParameters(
  spec: BenchActionSpec,
  params: Record<string, BenchParamValue>,
): Record<string, BenchParamValue> {
  const declared = new Map(spec.params.map((p) => [p.name, p]));
  for (const key of Object.keys(params)) {
    if (!declared.has(key)) {
      throw new BenchActionRejectedError(
        `Unknown parameter for ${spec.name}: ${key}`,
      );
    }
  }
  const clean: Record<string, BenchParamValue> = {};
  for (const [name, item] of declared) {
    if (!(name in params)) {
      throw new BenchActionRejectedError(
        `${spec.label} needs a value for ${item.label.toLowerCase()}`,
      );
    }
    const raw = params[name];
    if (item.type === "boolean") {
      if (typeof raw !== "boolean") {
        throw new BenchActionRejectedError(
          `${item.label} must be true or false`,
        );
      }
      clean[name] = raw;
    } else if (item.type === "number" || item.type === "integer") {
      if (typeof raw !== "number" || !Number.isFinite(raw)) {
        throw new BenchActionRejectedError(`${item.label} must be a number`);
      }
      if (item.type === "integer" && Math.trunc(raw) !== raw) {
        throw new BenchActionRejectedError(
          `${item.label} must be a whole number`,
        );
      }
      if (
        (item.min !== undefined && raw < item.min) ||
        (item.max !== undefined && raw > item.max)
      ) {
        throw new BenchActionRejectedError(
          `${item.label} must be between ${item.min} and ${item.max}${item.unit ? ` ${item.unit}` : ""}`,
        );
      }
      clean[name] = item.type === "integer" ? Math.trunc(raw) : raw;
    } else if (item.type === "choice") {
      const valid = (item.options ?? []).map((o) => o.value);
      if (typeof raw !== "string" || !valid.includes(raw)) {
        throw new BenchActionRejectedError(
          `${item.label} must be one of the listed options`,
        );
      }
      clean[name] = raw;
    } else {
      if (typeof raw !== "string" || !/^[A-Za-z0-9_-]{1,32}$/.test(raw)) {
        throw new BenchActionRejectedError(
          `${item.label} must be a short identifier using letters, numbers, hyphens or underscores`,
        );
      }
      clean[name] = raw;
    }
  }
  return clean;
}

function buildDebrief(
  bundle: StaticBenchProtocolBundle,
  evaluations: Record<string, [boolean | null, string]>,
  revealed: string[],
  note?: string,
): NonNullable<BenchRun["debrief"]> {
  const checkpoints: BenchCheckpoint[] = bundle.checkpoints.map((cp) => {
    const [met, detail] = evaluations[cp.id] ?? [
      null,
      "Checkpoint evaluated locally in static demo mode.",
    ];
    return {
      id: cp.id,
      severity: cp.severity,
      description: cp.description,
      rationale: cp.rationale,
      source: cp.source,
      met,
      detail,
    };
  });
  const applicable = checkpoints.filter((c) => c.met !== null);
  const missed: Record<"critical" | "major" | "minor", number> = {
    critical: applicable.filter((c) => c.severity === "critical" && !c.met)
      .length,
    major: applicable.filter((c) => c.severity === "major" && !c.met).length,
    minor: applicable.filter((c) => c.severity === "minor" && !c.met).length,
  };
  return {
    checkpoints,
    missed,
    met_count: applicable.filter((c) => c.met).length,
    applicable_count: applicable.length,
    all_critical_met: missed.critical === 0,
    revealed,
    note:
      note ??
      "Formative practice only. This debrief is not a grade, a competency record or a certification.",
  };
}

// ---------------------------------------------------------------------------
// 1. Micropipette Gravimetric Verification (drives PipetteBench3D + Schematic)
// ---------------------------------------------------------------------------

function waterDensity(celsius: number): number {
  const a1 = -3.983035;
  const a2 = 301.797;
  const a3 = 522528.9;
  const a4 = 69.34881;
  const a5 = 999.97495;
  return (
    (a5 *
      (1 -
        ((celsius + a1) * (celsius + a1) * (celsius + a2)) /
          (a3 * (celsius + a4)))) /
    1000
  );
}

function zFactor(celsius: number): number {
  const airDensity = 0.0012;
  const weightDensity = 8.0;
  return (
    (1 / (waterDensity(celsius) - airDensity)) *
    (1 - airDensity / weightDensity)
  );
}

function replayPipette(
  bundle: StaticBenchProtocolBundle,
  seed: number,
  mode: "guided" | "practice",
  actions: BenchAction[],
): BenchRun {
  const p = bundle.parameters;
  const nominal = Number(p.nominal_volume_ul ?? 1000);
  const readability = Number(p.balance_readability_mg ?? 0.1);
  const replicatesRequired = Number(p.replicates_required ?? 10);
  const [immLow, immHigh] = (p.immersion_mm_range as [number, number]) ?? [
    2, 4,
  ];
  const sysLimit = Number(p.systematic_limit_pct ?? 0.8);
  const randLimit = Number(p.random_limit_pct ?? 0.3);
  const faultProb = Number(p.fault_probability ?? 0.35);
  const meanTol = Number(p.mean_tolerance_ul ?? 0.5);
  const pctTol = Number(p.percent_tolerance ?? 0.05);

  const rng = new SeededRng(
    `${bundle.protocol.id}:${bundle.protocol.version}:${seed}`,
  );
  const faulty = rng.random() < faultProb;
  let fault: "none" | "bias" | "seal" = "none";
  let bias = rng.uniform(-0.4, 0.4) / 100;
  let sd = rng.uniform(0.06, 0.18) / 100;
  if (faulty) {
    fault = rng.choice(["bias", "seal"] as const);
    bias =
      fault === "bias"
        ? rng.choice([-1, 1]) * (rng.uniform(1.1, 2.2) / 100)
        : rng.uniform(-0.3, 0.3) / 100;
    sd =
      fault === "seal"
        ? rng.uniform(0.45, 0.8) / 100
        : rng.uniform(0.08, 0.18) / 100;
  }
  const waterC = Math.round(rng.uniform(19.5, 23.5) * 10) / 10;

  let clock = 0;
  let finished = false;
  let volumeUl = nominal / 2;
  let tip: { prewet: boolean; used: boolean } | null = null;
  let loaded: { relative: number; volume_ul: number } | null = null;
  let tempRead: number | null = null;
  let balanceMg = 0;
  let sinceTare: number[] = [];
  const replicates: {
    display_mg: number;
    mass_mg: number;
    volume_ul: number;
    cumulative: boolean;
  }[] = [];
  const deliveries: { volume_ul: number; touch_off: boolean }[] = [];
  const aspirations: {
    immersion_mm: number;
    vertical: boolean;
    prewet: boolean;
  }[] = [];
  const taredBeforeDispense: boolean[] = [];
  let report: {
    mean: number;
    systematic: number;
    cv: number;
    verdict: string;
  } | null = null;

  const actionSpecs = new Map(bundle.protocol.actions.map((a) => [a.name, a]));
  const log: BenchRun["log"] = [];
  const coach = (events: BenchEvent[], text: string) => {
    if (mode === "guided") events.push({ kind: "warning", text, data: {} });
  };

  for (let index = 0; index < actions.length; index += 1) {
    const action = actions[index];
    if (finished) {
      throw new BenchActionRejectedError(
        `Action ${index + 1} (${action.name}): This run has finished; start a new run to practise again`,
        index,
      );
    }
    const spec = actionSpecs.get(action.name);
    if (!spec) {
      throw new BenchActionRejectedError(
        `Action ${index + 1} (${action.name}): Unknown action`,
        index,
      );
    }
    let clean: Record<string, BenchParamValue>;
    try {
      clean = checkParameters(spec, action.params ?? {});
    } catch (err) {
      throw new BenchActionRejectedError(
        `Action ${index + 1} (${action.name}): ${(err as Error).message}`,
        index,
      );
    }
    const events: BenchEvent[] = [];
    const reject = (msg: string): never => {
      throw new BenchActionRejectedError(
        `Action ${index + 1} (${action.name}): ${msg}`,
        index,
      );
    };

    switch (action.name) {
      case "measure_water_temperature":
        clock += 1;
        tempRead = waterC;
        events.push({
          kind: "readout",
          text: `Test water reads ${tempRead.toFixed(1)} °C.`,
          data: { water_c: tempRead },
        });
        break;
      case "set_volume":
        if (loaded !== null) {
          reject("Dispense the liquid in the tip before changing the volume");
        }
        volumeUl = Number(clean.volume_ul);
        clock += 0.2;
        events.push({
          kind: "info",
          text: `Volume set to ${fmt(volumeUl)} µL.`,
          data: {},
        });
        break;
      case "fit_tip":
        if (tip !== null) reject("A tip is already fitted");
        tip = { prewet: false, used: false };
        clock += 0.2;
        events.push({ kind: "info", text: "A new tip is fitted.", data: {} });
        break;
      case "eject_tip":
        if (tip === null) reject("There is no tip to eject");
        tip = null;
        loaded = null;
        clock += 0.1;
        events.push({
          kind: "info",
          text: "The tip is ejected into the waste.",
          data: {},
        });
        break;
      case "prewet": {
        if (tip === null) reject("Fit a tip before pre-wetting");
        if (loaded !== null) reject("Dispense the liquid in the tip first");
        const cycles = Number(clean.cycles);
        if (cycles >= 1 && tip) tip.prewet = true;
        clock += 0.15 * cycles;
        events.push({
          kind: "info",
          text: `The tip is filled and emptied ${cycles} times in the reservoir and discarded to waste.`,
          data: {},
        });
        break;
      }
      case "tare":
        balanceMg = 0;
        sinceTare = [];
        clock += 0.3;
        events.push({
          kind: "info",
          text: "The balance is tared with the weighing vessel in place.",
          data: {},
        });
        break;
      case "aspirate": {
        if (tip === null) reject("Fit a tip before aspirating");
        if (loaded !== null) reject("The tip already holds liquid");
        const immersion = Number(clean.immersion_mm);
        const vertical = Boolean(clean.vertical);
        let relative = 0;
        events.push({
          kind: "info",
          text: "Water is aspirated from the reservoir.",
          data: {},
        });
        if (immersion < 1) {
          relative -= rng.uniform(0.02, 0.08);
          coach(events, "The tip barely touched the surface and drew in air.");
        } else if (immersion < immLow) {
          relative -= 0.002;
          coach(
            events,
            `Immerse the tip ${fmt(immLow)}–${fmt(immHigh)} mm; shallower risks drawing air.`,
          );
        } else if (immersion > immHigh) {
          relative += 0.0015 * (immersion - immHigh);
          coach(
            events,
            `The tip went deeper than ${fmt(immHigh)} mm, so liquid clings to the outside.`,
          );
        }
        if (!vertical) {
          relative -= 0.003;
          coach(
            events,
            "Aspirate with the pipette held vertical; tilting changes the volume drawn.",
          );
        }
        if (tip && !tip.prewet && !tip.used) {
          relative -= 0.003;
          coach(
            events,
            "The first aspiration into a dry tip delivers less: pre-wet it first.",
          );
        }
        aspirations.push({
          immersion_mm: immersion,
          vertical,
          prewet: Boolean(tip && (tip.prewet || tip.used)),
        });
        loaded = { relative, volume_ul: volumeUl };
        if (tip) tip.used = true;
        clock += 0.15;
        break;
      }
      case "dispense": {
        if (loaded === null) reject("The tip is empty");
        if (deliveries.length > replicates.length) {
          reject("Record the balance reading for the previous dispense first");
        }
        const touchOff = Boolean(clean.touch_off);
        events.push({
          kind: "info",
          text: "The water is dispensed into the weighing vessel.",
          data: {},
        });
        let relative = loaded!.relative;
        if (!touchOff) {
          relative -= 0.002;
          coach(
            events,
            "Touch the tip against the vessel wall so the last drop is delivered.",
          );
        }
        const vol =
          loaded!.volume_ul * (1 + bias + relative + rng.gauss(0, sd));
        const mass = vol / zFactor(waterC);
        taredBeforeDispense.push(sinceTare.length === 0);
        sinceTare.push(mass);
        balanceMg = sinceTare.reduce((a, b) => a + b, 0);
        deliveries.push({ volume_ul: loaded!.volume_ul, touch_off: touchOff });
        loaded = null;
        clock += 0.15;
        break;
      }
      case "read_balance": {
        if (deliveries.length === 0 || replicates.length >= deliveries.length) {
          reject("Record a reading after each dispense");
        }
        clock += 0.3;
        const display = Math.round(balanceMg / readability) * readability;
        const mass = sinceTare[sinceTare.length - 1];
        replicates.push({
          display_mg: display,
          mass_mg: mass,
          volume_ul: deliveries[deliveries.length - 1].volume_ul,
          cumulative: sinceTare.length > 1,
        });
        events.push({
          kind: "readout",
          text: `The balance shows ${display.toFixed(1)} mg.`,
          data: { mg: display },
        });
        break;
      }
      case "submit_report": {
        if (replicates.length < 2) {
          reject("Record at least two readings before reporting");
        }
        report = {
          mean: Number(clean.mean_volume_ul),
          systematic: Number(clean.systematic_error_pct),
          cv: Number(clean.random_error_cv_pct),
          verdict: String(clean.verdict),
        };
        finished = true;
        events.push({
          kind: "info",
          text: "The verification record is submitted.",
          data: {},
        });
        break;
      }
    }

    log.push({
      index,
      name: action.name,
      label: spec.label,
      params: action.params ?? {},
      clock_minutes: Math.round(clock * 100) / 100,
      events,
    });
  }

  const panels: BenchRun["panels"] = [
    {
      title: "Pipette",
      rows: [
        ["Pipette", `${fmt(nominal)} µL adjustable air-displacement pipette`],
        ["Volume setting", `${fmt(volumeUl)} µL`],
        [
          "Tip",
          tip === null
            ? "none"
            : tip.prewet
              ? "fitted, pre-wetted"
              : "fitted, dry",
        ],
        [
          "In tip",
          loaded === null ? "nothing" : `water (about ${fmt(volumeUl)} µL)`,
        ],
      ],
    },
    {
      title: "Bench",
      rows: [
        [
          "Balance",
          `${balanceMg.toFixed(1)} mg displayed (readability ${fmt(readability)} mg)`,
        ],
        [
          "Water temperature",
          tempRead === null ? "not measured" : `${tempRead.toFixed(1)} °C`,
        ],
        ["Readings recorded", String(replicates.length)],
      ],
    },
  ];
  if (replicates.length > 0) {
    panels.push({
      title: "Your balance readings after each dispense (mg)",
      rows: replicates.map((r, i) => [
        `Reading ${i + 1}`,
        r.display_mg.toFixed(1),
      ]),
    });
  }

  let debrief: BenchRun["debrief"] = null;
  if (finished) {
    const evals: Record<string, [boolean | null, string]> = {};
    evals["temperature-recorded"] = [
      tempRead !== null,
      tempRead !== null
        ? "Measured the water temperature, which sets the conversion from mass to volume."
        : "The water temperature was never measured, so the density correction could not be chosen.",
    ];
    const atNominal =
      replicates.length > 0 && replicates.every((r) => r.volume_ul === nominal);
    const vols = Array.from(new Set(replicates.map((r) => r.volume_ul))).sort(
      (a, b) => a - b,
    );
    evals["nominal-volume"] = [
      atNominal,
      `Readings were taken at [${vols.join(", ")}] µL; the test volume is the nominal ${fmt(nominal)} µL.`,
    ];
    const dryCount = aspirations.filter((a) => !a.prewet).length;
    evals["tip-prewetted"] = [
      aspirations.length > 0 && dryCount === 0,
      aspirations.length > 0 && dryCount === 0
        ? "Every tip was pre-wetted before its first measured aspiration."
        : `${dryCount} measured aspiration(s) went into a dry tip.`,
    ];
    const depthOk =
      aspirations.length > 0 &&
      aspirations.every(
        (a) => a.immersion_mm >= immLow && a.immersion_mm <= immHigh,
      );
    evals["immersion-depth"] = [
      depthOk,
      `Immersion depths used: ${Array.from(new Set(aspirations.map((a) => a.immersion_mm))).join(", ")} mm.`,
    ];
    const vertOk =
      aspirations.length > 0 && aspirations.every((a) => a.vertical);
    evals["vertical-aspiration"] = [
      vertOk,
      vertOk
        ? "Every aspiration was vertical."
        : "At least one aspiration was tilted.",
    ];
    const touchOk =
      deliveries.length > 0 && deliveries.every((d) => d.touch_off);
    evals["touch-off"] = [
      touchOk,
      touchOk
        ? "Every dispense ended with a touch-off."
        : "At least one dispense left the last drop on the tip.",
    ];
    const taredOk =
      taredBeforeDispense.length > 0 && taredBeforeDispense.every(Boolean);
    evals["tare-before-each"] = [
      taredOk,
      taredOk
        ? "The balance was tared before each dispense."
        : "Some readings were cumulative; they must be differenced.",
    ];
    evals["replicate-count"] = [
      replicates.length >= replicatesRequired,
      `${replicates.length} readings recorded; the procedure asks for ${replicatesRequired}.`,
    ];

    if (tempRead === null || replicates.length < 2 || report === null) {
      for (const k of [
        "report-mean",
        "report-systematic",
        "report-random",
        "report-verdict",
      ]) {
        evals[k] = [
          false,
          "No result can be checked without a temperature and at least two readings.",
        ];
      }
    } else {
      let prev = 0;
      const masses = replicates.map((r) => {
        const m = r.cumulative ? r.display_mg - prev : r.display_mg;
        prev = r.display_mg;
        return m;
      });
      const z = zFactor(tempRead);
      const volumes = masses.map((m) => m * z);
      const mean = volumes.reduce((a, b) => a + b, 0) / volumes.length;
      const variance =
        volumes.reduce((acc, v) => acc + (v - mean) ** 2, 0) /
        (volumes.length - 1);
      const stdev = Math.sqrt(variance);
      const systematic = ((mean - nominal) / nominal) * 100;
      const cv = (stdev / mean) * 100;
      const verdict =
        Math.abs(systematic) <= sysLimit && cv <= randLimit ? "pass" : "fail";

      evals["report-mean"] = [
        Math.abs(report.mean - mean) <= meanTol,
        `From your readings and Z = ${z.toFixed(4)} µL/mg, the mean is ${mean.toFixed(2)} µL; you reported ${fmt(report.mean)} µL.`,
      ];
      evals["report-systematic"] = [
        Math.abs(report.systematic - systematic) <= pctTol,
        `Systematic error = ${systematic.toFixed(2)}%; you reported ${fmt(report.systematic)}%.`,
      ];
      evals["report-random"] = [
        Math.abs(report.cv - cv) <= pctTol,
        `Random error (CV) = ${cv.toFixed(3)}%; you reported ${fmt(report.cv)}%.`,
      ];
      evals["report-verdict"] = [
        report.verdict === verdict,
        `Against limits ±${fmt(sysLimit)}% systematic and ${fmt(randLimit)}% random, your data give '${verdict}'; you reported '${report.verdict}'.`,
      ];
    }

    const faultDesc =
      fault === "none"
        ? "no fault"
        : fault === "bias"
          ? "a calibration offset"
          : "a worn piston seal";
    debrief = buildDebrief(bundle, evals, [
      `This pipette had ${faultDesc}: true bias ${(bias * 100).toFixed(2)}% and random spread ${(sd * 100).toFixed(2)}% before any technique error.`,
      "Technique errors (dry tip, depth, angle, missed touch-off) add to what the pipette itself does, so a sound pipette can fail a check run carelessly.",
    ]);
  }

  return {
    protocol_id: bundle.protocol.id,
    protocol_version: bundle.protocol.version,
    seed,
    mode,
    finished,
    clock_minutes: Math.round(clock * 100) / 100,
    panels,
    log,
    guidance: mode === "guided" ? bundle.guided_steps : null,
    debrief,
  };
}

// ---------------------------------------------------------------------------
// 2. Aseptic Medium Change (drives AsepticBench3D + Schematic)
// ---------------------------------------------------------------------------

const ASEPTIC_LABELS: Record<string, string> = {
  target_flask: "target culture flask",
  turbid_flask: "turbid culture flask",
  other_line_flask: "second cell-line flask",
  medium_lot_a: "fresh-medium lot A",
  medium_lot_b: "fresh-medium lot B",
  waste_container: "spent-medium waste container",
  pipettes: "sterile single-use pipettes",
  pipette_aid: "pipette aid",
  sterility_broth: "sterility-test broth tubes",
  antibiotics: "penicillin-streptomycin stock",
};

const ASEPTIC_EXPECTED_ZONE: Record<string, string> = {
  target_flask: "work_center",
  turbid_flask: "dirty_side",
  medium_lot_a: "clean_side",
  medium_lot_b: "clean_side",
  waste_container: "dirty_side",
  pipettes: "clean_side",
  pipette_aid: "clean_side",
  sterility_broth: "clean_side",
  antibiotics: "clean_side",
};

const ASEPTIC_AGENTS: Record<string, string> = {
  sterile_alcohol70: "sterile 70% isopropyl alcohol",
  nonsterile_alcohol70: "non-sterile 70% isopropyl alcohol",
  water: "water",
};

const ASEPTIC_LIDS: Record<string, string> = {
  held_above: "held above the opening",
  upright_clean_surface: "upright on a disinfected surface",
  face_down_surface: "face down on a surface",
};

const ASEPTIC_METHODS: Record<string, string> = {
  chemical_then_autoclave: "chemical decontamination followed by autoclaving",
  autoclave_only: "autoclaving only",
  no_treatment: "no treatment",
};

const ASEPTIC_SOURCES: Record<string, string> = {
  spent_medium: "spent-medium control",
  fresh_medium: "fresh-medium control",
  target_flask: "target-culture control",
};

const ASEPTIC_CONTAINMENT: Record<string, string> = {
  sealed_biohazard: "sealed biohazard container",
  open_bench_trash: "open bench trash",
};

const ASEPTIC_BOTTLES = new Set([
  "medium_lot_a",
  "medium_lot_b",
  "waste_container",
  "antibiotics",
]);
const ASEPTIC_BLOCKED = new Set([
  "front_opening",
  "front_grille",
  "rear_grille",
]);
const ASEPTIC_LOTS = ["medium_lot_a", "medium_lot_b"] as const;

function replayAseptic(
  bundle: StaticBenchProtocolBundle,
  seed: number,
  mode: "guided" | "practice",
  actions: BenchAction[],
): BenchRun {
  const p = bundle.parameters;
  const rng = new SeededRng(
    `${bundle.protocol.id}:${bundle.protocol.version}:${seed}`,
  );
  const expiredLot = rng.choice(ASEPTIC_LOTS);
  const validLot =
    expiredLot === "medium_lot_a" ? "medium_lot_b" : "medium_lot_a";
  const mollicuteLot =
    rng.random() < Number(p.mollicute_lot_probability ?? 0.3)
      ? rng.choice(ASEPTIC_LOTS)
      : null;
  const visibleLot =
    rng.random() < Number(p.visible_medium_lot_probability ?? 0.25)
      ? rng.choice(ASEPTIC_LOTS)
      : null;
  const dirtyInitial =
    rng.random() < Number(p.dirty_interior_probability ?? 0.35);

  const lowInc = (p.low_incubation_c as [number, number]) ?? [20, 25];
  const highInc = (p.high_incubation_c as [number, number]) ?? [30, 35];
  const medVolRange = (p.t75_medium_volume_ml as [number, number]) ?? [10, 15];
  const minDays = Number(p.sterility_min_days ?? 14);
  const dualEach = Number(p.dual_temp_min_days_each ?? 7);
  const visGrowthDays = Number(p.visible_growth_min_days ?? 3);

  let clock = 0;
  let finished = false;
  let inspected = false;
  let inspectionLate = false;
  let interiorAgent: string | null = null;
  let interiorCleanedBeforeItems = false;
  let interiorDirty = dirtyInitial;
  let uvMinutes = 0;
  const gloveEvents: { agent: string; clock: number }[] = [];
  const items = new Map<string, { zone: string; wiped: boolean }>();
  let itemLoadCount = 0;
  const unwipedItems = new Set<string>();
  const arrangementErrors: string[] = [];
  let stacked = false;
  let blockedZones = false;
  let maxBottles = 0;
  let otherLine = false;
  const disposed = new Map<
    string,
    { containment: string; decontaminated: boolean; open: boolean }
  >();
  const openContainers = new Map<string, string>();
  let openCount = 0;
  let firstOpenAt: number | null = null;
  let turbidOpened = false;
  let turbidEventAt: number | null = null;
  let flame = false;
  let transferCount = 0;
  let pipetteReuses = 0;
  let approachErrors = false;
  let motionErrors = false;
  let lidErrors = false;
  let criticalContact = false;
  let crossContamination = false;
  let spentRemoved = false;
  let spentVolume: number | null = null;
  let freshAdded = false;
  let freshVolume: number | null = null;
  let usedMedium: string | null = null;
  let visibleMediumUsed = false;
  let mollicuteTarget = false;
  const samples: {
    source: string;
    visible: boolean;
    mollicute: boolean;
  }[] = [];
  const incubations: { days: number; temperature_c: number }[] = [];
  let antibioticsAdded = false;
  let mycoplasmaRequested = false;
  let wasteMethod: string | null = null;
  let finalAgent: string | null = null;
  const productRisk: string[] = [];
  const personnelRisk: string[] = [];

  const inRange = (t: number, b: [number, number]) => t >= b[0] && t <= b[1];
  const validIncDays = () =>
    incubations
      .filter(
        (i) =>
          inRange(i.temperature_c, lowInc) || inRange(i.temperature_c, highInc),
      )
      .reduce((acc, i) => acc + i.days, 0);
  const dualTempOk = () => {
    let lowD = 0;
    let highD = 0;
    for (const item of incubations) {
      if (inRange(item.temperature_c, lowInc)) lowD += item.days;
      else if (inRange(item.temperature_c, highInc) && lowD >= dualEach) {
        highD += item.days;
      }
    }
    return lowD >= dualEach && highD >= dualEach;
  };
  const visibleTargetContaminated = () =>
    criticalContact || crossContamination || visibleMediumUsed;

  const actionSpecs = new Map(bundle.protocol.actions.map((a) => [a.name, a]));
  const log: BenchRun["log"] = [];
  const coach = (events: BenchEvent[], text: string) => {
    if (mode === "guided") events.push({ kind: "warning", text, data: {} });
  };

  for (let index = 0; index < actions.length; index += 1) {
    const action = actions[index];
    if (finished) {
      throw new BenchActionRejectedError(
        `Action ${index + 1} (${action.name}): This run has finished; start a new run to practise again`,
        index,
      );
    }
    const spec = actionSpecs.get(action.name);
    if (!spec) {
      throw new BenchActionRejectedError(
        `Action ${index + 1} (${action.name}): Unknown action`,
        index,
      );
    }
    let clean: Record<string, BenchParamValue>;
    try {
      clean = checkParameters(spec, action.params ?? {});
    } catch (err) {
      throw new BenchActionRejectedError(
        `Action ${index + 1} (${action.name}): ${(err as Error).message}`,
        index,
      );
    }
    const events: BenchEvent[] = [];
    const reject = (msg: string): never => {
      throw new BenchActionRejectedError(
        `Action ${index + 1} (${action.name}): ${msg}`,
        index,
      );
    };

    const recordTechnique = (
      pipetteFresh: boolean,
      tipContact: string,
      approach: string,
      motion: string,
      talking: boolean,
      step: string,
    ) => {
      transferCount += 1;
      if (!pipetteFresh) {
        pipetteReuses += 1;
        productRisk.push(`reused pipette during ${step}`);
        if (turbidOpened) crossContamination = true;
      }
      if (tipContact !== "sterile_only") {
        criticalContact = true;
        productRisk.push(
          `sterile pipette touched ${tipContact} during ${step}`,
        );
      }
      if (approach !== "side") {
        approachErrors = true;
        productRisk.push(`approached ${step} over the open container`);
      }
      if (motion !== "slow_gentle" || talking) {
        motionErrors = true;
        productRisk.push(`rapid movement or talking during ${step}`);
      }
      if (interiorDirty) {
        criticalContact = true;
        productRisk.push(
          `${step} while the cabinet interior was still contaminated`,
        );
      }
    };

    switch (action.name) {
      case "inspect_supplies":
        if (
          itemLoadCount ||
          openContainers.size ||
          transferCount ||
          samples.length
        ) {
          inspectionLate = true;
        }
        inspected = true;
        clock += 1;
        events.push({
          kind: "readout",
          text: `Class II cabinet certification is current; critical zone ${String(p.critical_zone_class ?? "ISO 5")}. ${ASEPTIC_LABELS[expiredLot]} is expired; ${ASEPTIC_LABELS[validLot]} is in date. Both lots are 0.22 µm filtered (does not exclude mollicutes). Target flask is clear; turbid flask is visibly turbid.`,
          data: { expired_lot: expiredLot, in_date_lot: validLot },
        });
        break;
      case "disinfect_interior": {
        const agent = String(clean.agent);
        if (agent === "sterile_alcohol70") interiorDirty = false;
        interiorAgent = agent;
        if (!itemLoadCount && !openContainers.size && !transferCount) {
          interiorCleanedBeforeItems = agent === "sterile_alcohol70";
        }
        clock += 3;
        events.push({
          kind: "info",
          text: `The empty cabinet interior is wiped with ${ASEPTIC_AGENTS[agent] ?? agent} and held for the written contact time.`,
          data: {},
        });
        if (agent !== "sterile_alcohol70") {
          coach(
            events,
            "Use a sterile disinfectant and allow contact time before aseptic work.",
          );
        }
        break;
      }
      case "run_uv_lamp":
        uvMinutes += Number(clean.minutes);
        clock += Number(clean.minutes);
        events.push({
          kind: "info",
          text: `The UV lamp runs for ${fmt(Number(clean.minutes))} min.`,
          data: {},
        });
        if (interiorAgent !== "sterile_alcohol70") {
          coach(
            events,
            "UV effectiveness is limited and does not replace chemical surface disinfection.",
          );
        }
        break;
      case "sanitize_gloves": {
        const agent = String(clean.agent);
        gloveEvents.push({ agent, clock });
        clock += 1;
        events.push({
          kind: "info",
          text: `Gloves are sanitized with ${ASEPTIC_AGENTS[agent] ?? agent}.`,
          data: {},
        });
        if (agent !== "sterile_alcohol70") {
          coach(
            events,
            "Use sterile alcohol and allow it to dry before touching sterile items.",
          );
        }
        break;
      }
      case "load_item": {
        const item = String(clean.item);
        const zone = String(clean.zone);
        const wiped = Boolean(clean.wiped);
        if (items.has(item)) {
          reject(`The ${ASEPTIC_LABELS[item]} is already in the cabinet`);
        }
        if (disposed.has(item)) {
          reject(`The ${ASEPTIC_LABELS[item]} has already been disposed of`);
        }
        items.set(item, { zone, wiped });
        itemLoadCount += 1;
        const bottlesInside = Array.from(items.keys()).filter((k) =>
          ASEPTIC_BOTTLES.has(k),
        ).length;
        maxBottles = Math.max(maxBottles, bottlesInside);
        events.push({
          kind: "info",
          text: `The ${ASEPTIC_LABELS[item]} is placed at the ${zone.replace(/_/g, " ")}.`,
          data: {},
        });
        if (!wiped) {
          unwipedItems.add(item);
          coach(
            events,
            "Surface-disinfect items before they enter the cabinet.",
          );
        }
        if (zone === "stacked") {
          stacked = true;
          coach(events, "Do not stack items inside the cabinet.");
        }
        if (ASEPTIC_BLOCKED.has(zone)) {
          blockedZones = true;
          coach(events, "Keep the front opening and grilles clear.");
        }
        if (
          ASEPTIC_EXPECTED_ZONE[item] &&
          zone !== ASEPTIC_EXPECTED_ZONE[item]
        ) {
          arrangementErrors.push(
            `${ASEPTIC_LABELS[item]} at ${zone.replace(/_/g, " ")}`,
          );
          coach(events, "Arrange the work area from clean to dirty.");
        }
        if (item === "other_line_flask") {
          otherLine = true;
          crossContamination = true;
          productRisk.push("a second cell line was brought into the cabinet");
          coach(
            events,
            "Never have more than one cell line in the cabinet at a time.",
          );
        }
        if (inspected && item === expiredLot) {
          coach(events, "That fresh-medium lot is expired.");
        }
        if (maxBottles > 1) {
          coach(
            events,
            "Keep only one medium or waste bottle inside at a time.",
          );
        }
        clock += 0.5;
        break;
      }
      case "remove_item": {
        const item = String(clean.item);
        const decontaminated = Boolean(clean.decontaminated);
        if (!items.has(item)) {
          reject(`The ${ASEPTIC_LABELS[item]} is not in the cabinet`);
        }
        if (openContainers.has(item)) {
          reject(`Close the ${ASEPTIC_LABELS[item]} before removing it`);
        }
        items.delete(item);
        events.push({
          kind: "info",
          text: `The ${ASEPTIC_LABELS[item]} is removed.`,
          data: {},
        });
        if (item === "turbid_flask" && !disposed.has("turbid_flask")) {
          personnelRisk.push(
            "turbid flask removed without sealed decontaminated disposal",
          );
          coach(
            events,
            "Dispose of the turbid flask in a sealed decontaminated biohazard container.",
          );
        }
        if (
          item === "waste_container" &&
          spentRemoved &&
          wasteMethod !== "chemical_then_autoclave" &&
          wasteMethod !== "autoclave_only"
        ) {
          personnelRisk.push(
            "spent-medium waste removed before decontamination",
          );
          coach(events, "Decontaminate culture waste before disposal.");
        }
        if (!decontaminated) {
          personnelRisk.push(
            `${ASEPTIC_LABELS[item]} removed without surface decontamination`,
          );
        }
        clock += 0.5;
        break;
      }
      case "open_container": {
        const container = String(clean.container);
        const lid = String(clean.lid_position);
        if (!items.has(container)) {
          reject(`The ${ASEPTIC_LABELS[container]} is not in the cabinet`);
        }
        if (openContainers.has(container)) {
          reject(`The ${ASEPTIC_LABELS[container]} is already open`);
        }
        openContainers.set(container, lid);
        openCount += 1;
        if (firstOpenAt === null) firstOpenAt = clock;
        events.push({
          kind: "info",
          text: `The ${ASEPTIC_LABELS[container]} is opened with its closure ${ASEPTIC_LIDS[lid] ?? lid}.`,
          data: {},
        });
        if (lid === "face_down_surface") {
          lidErrors = true;
          criticalContact = true;
          productRisk.push(
            `${ASEPTIC_LABELS[container]} closure placed face down`,
          );
          coach(events, "Never place a cap or closure face down.");
        }
        if (container === "turbid_flask") {
          turbidOpened = true;
          turbidEventAt = clock;
          crossContamination = true;
          coach(
            events,
            "Keep the visibly contaminated flask closed and contain it for disposal.",
          );
        }
        if (container === "other_line_flask") {
          otherLine = true;
          crossContamination = true;
          coach(
            events,
            "Never have more than one cell line in the cabinet at a time.",
          );
        }
        if (
          interiorDirty &&
          (container === "target_flask" ||
            container === "medium_lot_a" ||
            container === "medium_lot_b" ||
            container === "other_line_flask")
        ) {
          criticalContact = true;
        }
        clock += 0.5;
        break;
      }
      case "close_container": {
        const container = String(clean.container);
        if (!openContainers.has(container)) {
          reject(`The ${ASEPTIC_LABELS[container]} is not open`);
        }
        openContainers.delete(container);
        clock += 0.25;
        events.push({
          kind: "info",
          text: `The ${ASEPTIC_LABELS[container]} is closed.`,
          data: {},
        });
        break;
      }
      case "inspect_flask": {
        const container = String(clean.container);
        if (!items.has(container)) {
          reject(`The ${ASEPTIC_LABELS[container]} is not in the cabinet`);
        }
        const text =
          container === "target_flask"
            ? "Target flask: expected line label, adherent monolayer and clear spent medium."
            : container === "turbid_flask"
              ? "Turbid flask: same line label but visibly turbid medium; keep it closed and contain it."
              : "Second cell-line flask: a different line label; it must not enter this clean workflow.";
        clock += 0.5;
        events.push({ kind: "readout", text, data: {} });
        break;
      }
      case "remove_spent_medium":
        if (!openContainers.has("target_flask"))
          reject("Open the target flask first");
        if (!items.has("waste_container"))
          reject("Place the spent-medium waste container in the cabinet");
        if (spentRemoved) reject("The spent medium has already been removed");
        spentRemoved = true;
        spentVolume = Number(clean.volume_ml);
        recordTechnique(
          Boolean(clean.pipette_fresh),
          String(clean.tip_contact),
          String(clean.approach),
          String(clean.motion),
          Boolean(clean.talking),
          "spent-medium removal",
        );
        clock += 2;
        events.push({
          kind: "info",
          text: `${fmt(spentVolume)} mL of spent medium is transferred to the waste container.`,
          data: {},
        });
        break;
      case "add_fresh_medium": {
        if (!openContainers.has("target_flask"))
          reject("Open the target flask first");
        if (!spentRemoved) reject("Remove the spent medium first");
        if (freshAdded) reject("Fresh medium has already been added");
        const openLots = ASEPTIC_LOTS.filter((l) => openContainers.has(l));
        if (openLots.length === 0) reject("Open one fresh-medium lot");
        if (openLots.length > 1)
          reject("Only one fresh-medium lot may be open");
        const lot = openLots[0];
        usedMedium = lot;
        freshVolume = Number(clean.volume_ml);
        freshAdded = true;
        events.push({
          kind: "info",
          text: `${fmt(freshVolume)} mL of ${ASEPTIC_LABELS[lot]} is added to the target flask.`,
          data: {},
        });
        if (lot === expiredLot) {
          productRisk.push("expired fresh medium used");
          coach(events, "That lot is expired.");
        }
        if (lot === visibleLot) {
          visibleMediumUsed = true;
          productRisk.push(
            "visibly culturable contamination in the fresh-medium lot",
          );
        }
        if (lot === mollicuteLot) mollicuteTarget = true;
        recordTechnique(
          Boolean(clean.pipette_fresh),
          String(clean.tip_contact),
          String(clean.approach),
          String(clean.motion),
          Boolean(clean.talking),
          "fresh-medium addition",
        );
        clock += 2;
        break;
      }
      case "draw_sterility_sample": {
        if (!items.has("sterility_broth")) {
          reject("Place the sterility-test broth tubes in the cabinet");
        }
        const source = String(clean.source);
        const pipetteFresh = Boolean(clean.pipette_fresh);
        let lot: string | null = null;
        if (source === "spent_medium") {
          if (!openContainers.has("target_flask") || !spentRemoved) {
            reject("Open the target flask and remove spent medium first");
          }
        } else if (source === "fresh_medium") {
          const openLots = ASEPTIC_LOTS.filter((l) => openContainers.has(l));
          if (openLots.length !== 1) reject("Open one fresh-medium lot");
          lot = openLots[0];
        } else if (!openContainers.has("target_flask") || !freshAdded) {
          reject("Open the target flask after adding fresh medium");
        }
        if (!pipetteFresh) {
          pipetteReuses += 1;
          if (turbidOpened) crossContamination = true;
        }
        if (interiorDirty) criticalContact = true;
        const visible =
          source === "spent_medium"
            ? criticalContact || crossContamination
            : source === "fresh_medium"
              ? lot === visibleLot || criticalContact || crossContamination
              : visibleTargetContaminated();
        const mollicute =
          source === "fresh_medium"
            ? lot === mollicuteLot
            : source === "target_flask"
              ? mollicuteTarget
              : false;
        samples.push({ source, visible, mollicute });
        clock += 1;
        events.push({
          kind: "info",
          text: `A ${ASEPTIC_SOURCES[source] ?? source} sample is drawn into sterility broth.`,
          data: {},
        });
        break;
      }
      case "incubate_samples": {
        if (samples.length === 0)
          reject("Draw at least one sterility-control sample first");
        const days = Number(clean.days);
        const temp = Number(clean.temperature_c);
        incubations.push({ days, temperature_c: temp });
        clock += days * 1440;
        events.push({
          kind: "info",
          text: `The sterility samples are incubated for ${fmt(days)} d at ${fmt(temp)} °C.`,
          data: {},
        });
        if (!inRange(temp, lowInc) && !inRange(temp, highInc)) {
          coach(
            events,
            "Media-fill incubation should not be outside 20–35 °C.",
          );
        }
        break;
      }
      case "inspect_samples": {
        if (samples.length === 0)
          reject("There are no sterility-control samples");
        const vDays = validIncDays();
        const parts = samples.map(
          (s) =>
            `${ASEPTIC_SOURCES[s.source]}: ${s.visible && vDays >= visGrowthDays ? "turbid" : "no visible growth"}`,
        );
        clock += 1;
        events.push({ kind: "readout", text: parts.join("; "), data: {} });
        break;
      }
      case "submit_mycoplasma_test":
        if (!items.has("target_flask") && !freshAdded) {
          reject("The target culture must be available for testing");
        }
        if (mycoplasmaRequested)
          reject("A mycoplasma test has already been submitted");
        mycoplasmaRequested = true;
        clock += 1;
        events.push({
          kind: "info",
          text: "A dedicated mycoplasma assay is submitted for the target culture.",
          data: {},
        });
        break;
      case "add_antibiotics":
        if (!items.has("antibiotics"))
          reject("The penicillin-streptomycin stock is not in the cabinet");
        if (!openContainers.has("target_flask"))
          reject("Open the target flask first");
        if (!freshAdded)
          reject("Add fresh medium before deciding on antibiotics");
        if (antibioticsAdded) reject("Antibiotics have already been added");
        antibioticsAdded = true;
        productRisk.push("antibiotics used to mask possible contamination");
        clock += 1;
        events.push({
          kind: "info",
          text: "Penicillin-streptomycin is added to the target flask.",
          data: {},
        });
        coach(
          events,
          "Antibiotics are not a substitute for aseptic technique.",
        );
        break;
      case "dispose_flask": {
        const container = String(clean.container);
        const containment = String(clean.containment);
        const decontaminated = Boolean(clean.decontaminated);
        if (!items.has(container)) {
          reject(`The ${ASEPTIC_LABELS[container]} is not in the cabinet`);
        }
        const wasOpen = openContainers.has(container);
        openContainers.delete(container);
        items.delete(container);
        disposed.set(container, { containment, decontaminated, open: wasOpen });
        if (container === "turbid_flask" && turbidEventAt === null) {
          turbidEventAt = clock;
        }
        if (container === "other_line_flask") otherLine = true;
        clock += 1;
        events.push({
          kind: "info",
          text: `The ${ASEPTIC_LABELS[container]} is disposed of in a ${ASEPTIC_CONTAINMENT[containment] ?? containment}.`,
          data: {},
        });
        if (
          container === "turbid_flask" &&
          (wasOpen || containment !== "sealed_biohazard" || !decontaminated)
        ) {
          coach(
            events,
            "Keep the turbid flask closed and dispose of it sealed and decontaminated.",
          );
        }
        break;
      }
      case "decontaminate_waste": {
        if (!items.has("waste_container")) {
          reject("The spent-medium waste container is not in the cabinet");
        }
        if (!spentRemoved) reject("No spent medium has been collected");
        const method = String(clean.method);
        wasteMethod = method;
        clock += 15;
        events.push({
          kind: "info",
          text: `The waste container is treated by ${ASEPTIC_METHODS[method] ?? method}.`,
          data: {},
        });
        if (method === "no_treatment") {
          personnelRisk.push("culture waste not decontaminated");
          coach(
            events,
            "All waste culture material must be decontaminated before disposal.",
          );
        }
        break;
      }
      case "light_burner":
        flame = true;
        productRisk.push("open flame used in the cabinet");
        clock += 1;
        events.push({
          kind: "info",
          text: "A burner is lit inside the cabinet.",
          data: {},
        });
        coach(
          events,
          "A burner disrupts cabinet airflow and must not be used for routine cell culture.",
        );
        break;
      case "final_clean": {
        if (items.size > 0) reject("Remove every item from the cabinet first");
        const agent = String(clean.agent);
        finalAgent = agent;
        if (agent === "sterile_alcohol70") interiorDirty = false;
        clock += 3;
        events.push({
          kind: "info",
          text: `The empty cabinet interior receives a final wipe with ${ASEPTIC_AGENTS[agent] ?? agent}.`,
          data: {},
        });
        if (agent !== "sterile_alcohol70") {
          coach(events, "Finish with a sterile disinfectant wipe.");
        }
        break;
      }
      case "finish_session":
        finished = true;
        events.push({ kind: "info", text: "The session is closed.", data: {} });
        if (freshAdded) {
          const vis = visibleTargetContaminated();
          events.push({
            kind: "consequence",
            text:
              antibioticsAdded && vis
                ? "The antibiotic-supplemented culture remains deceptively clear, but antibiotics did not sterilize it."
                : vis
                  ? "Within two days, the target culture becomes visibly turbid."
                  : "The target culture remains visibly clear.",
            data: {},
          });
          if (mollicuteTarget) {
            events.push({
              kind: "consequence",
              text: mycoplasmaRequested
                ? "The dedicated mycoplasma assay returns positive."
                : "No dedicated mycoplasma assay was submitted; an invisible mollicute contamination could persist.",
              data: {},
            });
          } else if (mycoplasmaRequested) {
            events.push({
              kind: "consequence",
              text: "The dedicated mycoplasma assay returns negative.",
              data: {},
            });
          }
        }
        break;
    }

    log.push({
      index,
      name: action.name,
      label: spec.label,
      params: action.params ?? {},
      clock_minutes: Math.round(clock * 100) / 100,
      events,
    });
  }

  const cabinetRows: [string, string][] = [
    ["Critical zone", String(p.critical_zone_class ?? "ISO 5 (Class 100)")],
    [
      "Interior",
      interiorAgent
        ? (ASEPTIC_AGENTS[interiorAgent] ?? interiorAgent)
        : "not disinfected",
    ],
    ["UV lamp", uvMinutes > 0 ? `${fmt(uvMinutes)} min` : "not used"],
  ];
  if (flame) cabinetRows.push(["Open flame", "lit"]);

  const insideRows: [string, string][] = Array.from(items.entries()).map(
    ([name, info]) => [
      ASEPTIC_LABELS[name] ?? name,
      `${info.zone.replace(/_/g, " ")}${info.wiped ? "" : ", not wiped"}`,
    ],
  );
  const panels: BenchRun["panels"] = [
    { title: "Cabinet", rows: cabinetRows },
    {
      title: "Inside the cabinet",
      rows: insideRows.length > 0 ? insideRows : [["—", "empty"]],
    },
  ];
  if (openContainers.size > 0) {
    panels.push({
      title: "Open containers",
      rows: Array.from(openContainers.entries()).map(([name, lid]) => [
        ASEPTIC_LABELS[name] ?? name,
        ASEPTIC_LIDS[lid] ?? lid,
      ]),
    });
  }
  const cultureRows: [string, string][] = [];
  if (items.has("target_flask")) {
    cultureRows.push([
      "Target flask",
      antibioticsAdded
        ? "clear at this point; penicillin-streptomycin added"
        : "clear at this point",
    ]);
  } else if (disposed.has("target_flask")) {
    cultureRows.push(["Target flask", "disposed"]);
  }
  if (items.has("turbid_flask")) {
    cultureRows.push(["Turbid flask", "visibly turbid"]);
  } else if (disposed.has("turbid_flask")) {
    const d = disposed.get("turbid_flask")!;
    cultureRows.push([
      "Turbid flask",
      `disposed in a ${ASEPTIC_CONTAINMENT[d.containment] ?? d.containment}`,
    ]);
  }
  if (spentRemoved && spentVolume !== null) {
    cultureRows.push(["Spent medium removed", `${fmt(spentVolume)} mL`]);
  }
  if (freshAdded && freshVolume !== null && usedMedium) {
    cultureRows.push([
      "Fresh medium added",
      `${fmt(freshVolume)} mL from ${ASEPTIC_LABELS[usedMedium]}`,
    ]);
  }
  if (cultureRows.length > 0) {
    panels.push({ title: "Culture", rows: cultureRows });
  }
  if (samples.length > 0) {
    panels.push({
      title: "Sterility controls",
      rows: [
        ["Samples", String(samples.length)],
        ["Valid incubation", `${fmt(validIncDays())} d`],
        ...incubations.map((i): [string, string] => [
          `${fmt(i.days)} d`,
          `${fmt(i.temperature_c)} °C`,
        ]),
      ],
    });
  }
  if (spentRemoved && spentVolume !== null) {
    panels.push({
      title: "Waste",
      rows: [
        ["Collected", `${fmt(spentVolume)} mL`],
        [
          "Decontamination",
          wasteMethod
            ? (ASEPTIC_METHODS[wasteMethod] ?? wasteMethod)
            : "not decontaminated",
        ],
      ],
    });
  }

  let debrief: BenchRun["debrief"] = null;
  if (finished) {
    const sterileGloves = gloveEvents
      .filter((e) => e.agent === "sterile_alcohol70")
      .map((e) => e.clock);
    const turbidDisp = disposed.get("turbid_flask");
    const pipetteActions = transferCount + samples.length;
    const vDays = validIncDays();
    const evals: Record<string, [boolean | null, string]> = {
      "supplies-inspected": [
        inspected && !inspectionLate,
        inspected
          ? "Supplies were inspected before loading or opening."
          : "The supplies were never inspected.",
      ],
      "medium-in-date": [
        usedMedium !== null && usedMedium !== expiredLot,
        `Medium used: ${usedMedium ? ASEPTIC_LABELS[usedMedium] : "none"}.`,
      ],
      "interior-disinfected-before-work": [
        interiorCleanedBeforeItems,
        `Interior agent before work: ${interiorAgent ? ASEPTIC_AGENTS[interiorAgent] : "none"}.`,
      ],
      "items-surface-disinfected": [
        itemLoadCount > 0 && unwipedItems.size === 0,
        unwipedItems.size === 0
          ? "Every loaded item was surface-disinfected."
          : `Not disinfected: ${Array.from(unwipedItems)
              .map((k) => ASEPTIC_LABELS[k])
              .join(", ")}.`,
      ],
      "gloves-sanitized": [
        firstOpenAt !== null &&
          sterileGloves.some((c) => c <= firstOpenAt!) &&
          (turbidEventAt === null ||
            sterileGloves.some((c) => c >= turbidEventAt!)),
        firstOpenAt === null
          ? "No container was opened."
          : "Gloves must be sanitized with sterile alcohol before opening and after handling the turbid flask.",
      ],
      "one-cell-line-only": [
        !otherLine,
        !otherLine
          ? "Only one cell line was present."
          : "A second cell line was brought into the cabinet.",
      ],
      "bottles-one-at-a-time": [
        maxBottles <= 1,
        `Maximum medium/waste bottles inside at once: ${maxBottles}.`,
      ],
      "no-inside-stacking": [
        !stacked,
        !stacked
          ? "No items were stacked."
          : "Items were stacked inside the cabinet.",
      ],
      "grilles-and-opening-clear": [
        !blockedZones,
        !blockedZones
          ? "The front opening and grilles remained clear."
          : "The front opening or a grille was blocked.",
      ],
      "clean-to-dirty-arrangement": [
        itemLoadCount > 0 && arrangementErrors.length === 0,
        arrangementErrors.length === 0
          ? "Clean, work and dirty items were arranged correctly."
          : arrangementErrors.join("; "),
      ],
      "no-open-flame": [
        !flame,
        !flame
          ? "No open flame was used."
          : "An open flame was used in the cabinet.",
      ],
      "side-approach-not-over": [
        transferCount > 0 && !approachErrors,
        transferCount > 0 && !approachErrors
          ? "Manipulations were approached from the side."
          : "Ensure transfers are approached from the side rather than over open vessels.",
      ],
      "slow-gentle-manipulation": [
        transferCount > 0 && !motionErrors,
        transferCount > 0 && !motionErrors
          ? "Movements were slow and quiet."
          : "Avoid rapid motion or talking near the critical zone.",
      ],
      "caps-never-face-down": [
        openCount > 0 && !lidErrors,
        openCount > 0 && !lidErrors
          ? "No closure was placed face down."
          : "Open vessels without placing closures face down.",
      ],
      "sterile-items-touch-nothing-dirty": [
        openCount > 0 && !criticalContact,
        openCount > 0 && !criticalContact
          ? "Sterile items did not contact dirty surfaces."
          : "Sterile items contacted a dirty surface or uncleaned interior.",
      ],
      "fresh-pipette-per-flask": [
        pipetteActions > 0 && pipetteReuses === 0,
        pipetteActions > 0 && pipetteReuses === 0
          ? "A fresh pipette was used for every transfer and sample."
          : `Pipette reuses: ${pipetteReuses}.`,
      ],
      "medium-volume-in-range": [
        freshAdded &&
          freshVolume !== null &&
          freshVolume >= medVolRange[0] &&
          freshVolume <= medVolRange[1],
        freshAdded && freshVolume !== null
          ? `Fresh medium added: ${fmt(freshVolume)} mL; typical range ${medVolRange[0]}–${medVolRange[1]} mL.`
          : "Fresh medium was not added.",
      ],
      "sterility-samples-incubated": [
        samples.length > 0 && vDays >= minDays,
        `Valid incubation: ${fmt(vDays)} d; at least ${minDays} d required.`,
      ],
      "dual-temperature-incubation": [
        samples.length > 0 && dualTempOk(),
        `At least ${dualEach} d at ${lowInc[0]}–${lowInc[1]} °C followed by ${dualEach} d at ${highInc[0]}–${highInc[1]} °C.`,
      ],
      "contaminated-flasks-contained": [
        Boolean(
          turbidDisp &&
          turbidDisp.containment === "sealed_biohazard" &&
          turbidDisp.decontaminated &&
          !turbidOpened,
        ),
        turbidDisp && !turbidOpened
          ? "The turbid flask remained closed and was contained for disposal."
          : "The turbid flask was not properly contained and disposed of.",
      ],
      "no-antibiotic-rescue": [
        !antibioticsAdded,
        !antibioticsAdded
          ? "Antibiotics were not used to mask contamination."
          : "Antibiotics were added to mask possible contamination.",
      ],
      "mycoplasma-test-requested": [
        mycoplasmaRequested,
        mycoplasmaRequested
          ? "A dedicated mycoplasma assay was submitted."
          : "No dedicated mycoplasma assay was submitted.",
      ],
      "post-session-clean": [
        finalAgent === "sterile_alcohol70",
        `Final wipe: ${finalAgent ? ASEPTIC_AGENTS[finalAgent] : "none"}.`,
      ],
      "uv-not-a-substitute": [
        uvMinutes === 0 ? null : interiorAgent === "sterile_alcohol70",
        uvMinutes === 0
          ? "UV was not used."
          : interiorAgent === "sterile_alcohol70"
            ? "UV supplemented chemical disinfection."
            : "UV was used without adequate chemical disinfection.",
      ],
      "waste-decontaminated": [
        !spentRemoved
          ? null
          : wasteMethod === "chemical_then_autoclave" ||
            wasteMethod === "autoclave_only",
        !spentRemoved
          ? "No spent medium was collected."
          : `Waste method: ${wasteMethod ? ASEPTIC_METHODS[wasteMethod] : "none"}.`,
      ],
    };

    debrief = buildDebrief(bundle, evals, [
      `Initial cabinet interior contamination: ${dirtyInitial ? "present" : "absent"}.`,
      `${ASEPTIC_LABELS[expiredLot]} was expired; ${ASEPTIC_LABELS[validLot]} was in date.`,
      `Hidden mollicute contamination: ${mollicuteLot ? ASEPTIC_LABELS[mollicuteLot] : "none"}.`,
      `Hidden visibly culturable medium contamination: ${visibleLot ? ASEPTIC_LABELS[visibleLot] : "none"}.`,
      `Product risks: ${productRisk.join("; ") || "none recorded"}.`,
      `Personnel risks: ${personnelRisk.join("; ") || "none recorded"}.`,
    ]);
  }

  return {
    protocol_id: bundle.protocol.id,
    protocol_version: bundle.protocol.version,
    seed,
    mode,
    finished,
    clock_minutes: Math.round(clock * 100) / 100,
    panels,
    log,
    guidance: mode === "guided" ? bundle.guided_steps : null,
    debrief,
  };
}

// ---------------------------------------------------------------------------
// 3. Hemocytometer Cell Count & Viability (drives HemocytometerField + Schematic)
// ---------------------------------------------------------------------------

function replayHemocytometer(
  bundle: StaticBenchProtocolBundle,
  seed: number,
  mode: "guided" | "practice",
  actions: BenchAction[],
): BenchRun {
  const p = bundle.parameters;
  const chamberVolMl = Number(p.chamber_volume_ml ?? 0.0001);
  const targetDilution = Number(p.target_dilution ?? 2);
  const countRange = (p.count_range as [number, number]) ?? [20, 80];

  const rng = new SeededRng(
    `${bundle.protocol.id}:${bundle.protocol.version}:${seed}`,
  );
  const hiddenConc = rng.uniform(0.5e6, 1.5e6);
  const hiddenViability = rng.uniform(0.72, 0.97);

  let clock = 0;
  let finished = false;
  let mixed = false;
  let sampleUl: number | null = null;
  let dyeUl: number | null = null;
  let dilution: number | null = null;
  let coverslip = false;
  const loaded = new Set<string>();
  const chambers = new Map<
    string,
    {
      id: string;
      x: number;
      y: number;
      stained: boolean;
      boundary: "include" | "exclude" | null;
      decision: string | null;
    }[]
  >();
  let current: string | null = null;
  const counts = new Map<string, { viable: number; stained: number }>();
  let report: {
    concentration: number;
    viability: number;
    uncertainty: number;
  } | null = null;

  const makeChamber = (chamber: string) => {
    let expected = (hiddenConc / (dilution ?? 2)) * chamberVolMl;
    if (!mixed) expected *= chamber === "A" ? 0.6 : 1.4;
    const count = Math.max(4, Math.min(96, Math.round(expected)));
    const fieldRng = new SeededRng(`${bundle.protocol.id}:field:${chamber}`);
    const cells = [];
    for (let i = 0; i < count; i += 1) {
      let x: number;
      let y: number;
      let boundary: "include" | "exclude" | null = null;
      if (i < 4) {
        x = 0;
        y = 0.15 + i * 0.2;
        boundary = "include";
      } else if (i < 8) {
        x = 0.15 + (i - 4) * 0.2;
        y = 0;
        boundary = "include";
      } else if (i < 10) {
        x = 1;
        y = 0.3 + (i - 8) * 0.4;
        boundary = "exclude";
      } else if (i < 12) {
        x = 0.3 + (i - 10) * 0.4;
        y = 1;
        boundary = "exclude";
      } else {
        x = fieldRng.uniform(0.06, 0.94);
        y = fieldRng.uniform(0.06, 0.94);
      }
      cells.push({
        id: `${chamber}-${i}`,
        x: Math.round(x * 10000) / 10000,
        y: Math.round(y * 10000) / 10000,
        stained: fieldRng.random() > hiddenViability,
        boundary,
        decision: null,
      });
    }
    chambers.set(chamber, cells);
    current = chamber;
  };

  const actionSpecs = new Map(bundle.protocol.actions.map((a) => [a.name, a]));
  const log: BenchRun["log"] = [];
  const coach = (events: BenchEvent[], text: string) => {
    if (mode === "guided") events.push({ kind: "warning", text, data: {} });
  };

  for (let index = 0; index < actions.length; index += 1) {
    const action = actions[index];
    if (finished) {
      throw new BenchActionRejectedError(
        `Action ${index + 1} (${action.name}): This run has finished`,
        index,
      );
    }
    const spec = actionSpecs.get(action.name);
    if (!spec) {
      throw new BenchActionRejectedError(
        `Action ${index + 1} (${action.name}): Unknown action`,
        index,
      );
    }
    let clean: Record<string, BenchParamValue>;
    try {
      clean = checkParameters(spec, action.params ?? {});
    } catch (err) {
      throw new BenchActionRejectedError(
        `Action ${index + 1} (${action.name}): ${(err as Error).message}`,
        index,
      );
    }
    const events: BenchEvent[] = [];
    const reject = (msg: string): never => {
      throw new BenchActionRejectedError(
        `Action ${index + 1} (${action.name}): ${msg}`,
        index,
      );
    };

    switch (action.name) {
      case "mix_sample": {
        const seconds = Number(clean.seconds);
        mixed = seconds >= 5;
        clock += seconds / 60;
        events.push({
          kind: "info",
          text: `The suspension is mixed for ${fmt(seconds)} s.`,
          data: {},
        });
        if (!mixed) {
          coach(
            events,
            "Mix long enough to resuspend settled cells before taking a sample.",
          );
        }
        break;
      }
      case "prepare_dilution":
        if (loaded.size > 0)
          reject("Start a new run to change a loaded dilution");
        sampleUl = Number(clean.sample_ul);
        dyeUl = Number(clean.dye_ul);
        dilution = (sampleUl + dyeUl) / sampleUl;
        clock += 1;
        events.push({
          kind: "info",
          text: `Prepared ${fmt(sampleUl)} µL cell suspension with ${fmt(dyeUl)} µL trypan blue; dilution factor ${fmt(dilution)}.`,
          data: {},
        });
        if (!mixed) {
          coach(events, "The sample was not adequately mixed before sampling.");
        }
        break;
      case "place_coverslip":
        coverslip = true;
        clock += 0.2;
        events.push({
          kind: "info",
          text: "The coverslip is seated over both counting chambers.",
          data: {},
        });
        break;
      case "load_chamber": {
        const chamber = String(clean.chamber);
        if (dilution === null) reject("Prepare the cell and dye mixture first");
        if (!coverslip) reject("Seat the coverslip before loading the chamber");
        if (loaded.has(chamber)) reject("This chamber is already loaded");
        loaded.add(chamber);
        makeChamber(chamber);
        clock += 0.5;
        events.push({
          kind: "readout",
          text: `Chamber ${chamber} is filled by capillary action. The synthetic microscope field is now visible.`,
          data: {},
        });
        break;
      }
      case "select_chamber": {
        const chamber = String(clean.chamber);
        if (!loaded.has(chamber))
          reject("Load this chamber before inspecting it");
        current = chamber;
        events.push({
          kind: "info",
          text: `Chamber ${chamber} is centred in the microscope view.`,
          data: {},
        });
        break;
      }
      case "mark_cell": {
        if (!current) reject("Load and inspect a chamber first");
        const cells = chambers.get(current!) ?? [];
        const target = cells.find((c) => c.id === String(clean.cell_id));
        if (!target) {
          throw new BenchActionRejectedError(
            `Action ${index + 1} (${action.name}): That cell is not in the current field`,
            index,
          );
        }
        target.decision = String(clean.classification);
        clock += 0.02;
        break;
      }
      case "record_tally": {
        const chamber = String(clean.chamber);
        if (!loaded.has(chamber))
          reject("Load this chamber before recording its tally");
        const cells = chambers.get(chamber) ?? [];
        if (cells.some((c) => c.decision === null)) {
          reject("Classify every visible cell before recording the tally");
        }
        const unstained = Number(clean.unstained);
        const stained = Number(clean.stained);
        counts.set(chamber, { viable: unstained, stained });
        clock += 0.5;
        events.push({
          kind: "readout",
          text: `Chamber ${chamber}: ${unstained} unstained and ${stained} stained cells recorded.`,
          data: {},
        });
        break;
      }
      case "submit_report":
        if (counts.size < 2) {
          reject("Record tallies from both chambers before submitting");
        }
        report = {
          concentration: Number(clean.concentration_cells_ml),
          viability: Number(clean.viability_pct),
          uncertainty: Number(clean.relative_counting_uncertainty_pct),
        };
        finished = true;
        events.push({
          kind: "info",
          text: "The cell-count record is submitted for debrief.",
          data: {},
        });
        break;
    }

    log.push({
      index,
      name: action.name,
      label: spec.label,
      params: action.params ?? {},
      clock_minutes: Math.round(clock * 100) / 100,
      events,
    });
  }

  const panels: BenchRun["panels"] = [
    {
      title: "Preparation",
      rows: [
        ["Sample", "synthetic non-human suspension culture"],
        ["Suspension mixed", mixed ? "yes" : "no"],
        [
          "Dilution",
          dilution === null
            ? "not prepared"
            : `${fmt(sampleUl!)} µL sample + ${fmt(dyeUl!)} µL trypan blue (1:${fmt(dilution)})`,
        ],
        ["Coverslip", coverslip ? "seated" : "not seated"],
        ["Chambers loaded", Array.from(loaded).sort().join(", ") || "none"],
      ],
    },
  ];
  if (current !== null) {
    const cCounts = counts.get(current) ?? { viable: 0, stained: 0 };
    const cells = chambers.get(current) ?? [];
    const field = cells
      .map(
        (c) =>
          `${c.id} at x=${fmt(c.x)}, y=${fmt(c.y)}; ${c.stained ? "stained" : "unstained"}; decision: ${c.decision ?? "pending"}`,
      )
      .join("; ");
    panels.push({
      title: `Microscope field: chamber ${current}`,
      rows: [
        [
          "Rule",
          "Count cells touching the top and left boundaries; exclude bottom and right.",
        ],
        [
          "Your tally",
          `${cCounts.viable} unstained + ${cCounts.stained} stained`,
        ],
        ["Visible cells", field],
      ],
    });
  }
  if (counts.size > 0) {
    panels.push({
      title: "Recorded chamber tallies",
      rows: Array.from(counts.entries())
        .sort(([a], [b]) => a.localeCompare(b))
        .map(([ch, t]) => [
          `Chamber ${ch}`,
          `${t.viable} unstained; ${t.stained} stained`,
        ]),
    });
  }

  let debrief: BenchRun["debrief"] = null;
  if (finished) {
    const viable = Array.from(counts.values()).reduce(
      (a, b) => a + b.viable,
      0,
    );
    const stained = Array.from(counts.values()).reduce(
      (a, b) => a + b.stained,
      0,
    );
    const total = viable + stained;
    const expConc =
      counts.size >= 2 && dilution !== null
        ? (viable / 2 / chamberVolMl) * dilution
        : 0;
    const expViab = total > 0 ? (viable / total) * 100 : 0;
    const expUnc = total > 0 ? 100 / Math.sqrt(total) : 100;

    const densityOk =
      chambers.size > 0 &&
      Array.from(chambers.values()).every(
        (cells) =>
          cells.length >= countRange[0] && cells.length <= countRange[1],
      );
    const boundaryOk =
      chambers.size > 0 &&
      Array.from(chambers.values()).every((cells) =>
        cells.every(
          (c) =>
            c.decision ===
            (c.boundary === "exclude"
              ? "exclude"
              : c.stained
                ? "stained"
                : "unstained"),
        ),
      );
    const evals: Record<string, [boolean | null, string]> = {
      "mixed-before-sampling": [
        mixed,
        "Mix the suspension before withdrawing the sample.",
      ],
      "dilution-recorded": [
        dilution !== null && Math.abs(dilution - targetDilution) < 1e-9,
        `The exercise uses a 1:${fmt(targetDilution)} sample-plus-dye dilution; you prepared ${dilution ?? "none"}.`,
      ],
      "coverslip-before-loading": [
        coverslip,
        "Seat the coverslip before capillary loading.",
      ],
      "both-chambers": [
        counts.size === 2,
        "Count both chambers independently.",
      ],
      "countable-density": [
        densityOk,
        `Each chamber should contain ${countRange[0]}–${countRange[1]} synthetic cells.`,
      ],
      "boundary-rule": [
        boundaryOk,
        "Every cell needs a stain classification; the top/left inclusion rule is part of the field record.",
      ],
      "report-concentration": [
        Boolean(
          report &&
          Math.abs(report.concentration - expConc) <=
            expConc * (Number(p.concentration_tolerance_pct ?? 5) / 100),
        ),
        `From your tallies: concentration = ${roundSig(expConc, 4)}; you reported ${report?.concentration ?? "none"}.`,
      ],
      "report-viability": [
        Boolean(
          report &&
          Math.abs(report.viability - expViab) <=
            expViab * (Number(p.viability_tolerance_pct ?? 3) / 100),
        ),
        `From your tallies: viability = ${roundSig(expViab, 4)}%; you reported ${report?.viability ?? "none"}%.`,
      ],
      "report-uncertainty": [
        Boolean(
          report &&
          Math.abs(report.uncertainty - expUnc) <=
            expUnc * (Number(p.uncertainty_tolerance_pct ?? 5) / 100),
        ),
        `From your tallies: uncertainty = ${roundSig(expUnc, 4)}%; you reported ${report?.uncertainty ?? "none"}%.`,
      ],
    };
    debrief = buildDebrief(bundle, evals, [
      `The synthetic culture's generating concentration was ${hiddenConc.toExponential(2)} cells/mL with ${(hiddenViability * 100).toFixed(1)}% generating viability.`,
      "The counting uncertainty is the Poisson approximation 100/√N percent.",
    ]);
  }

  return {
    protocol_id: bundle.protocol.id,
    protocol_version: bundle.protocol.version,
    seed,
    mode,
    finished,
    clock_minutes: Math.round(clock * 100) / 100,
    panels,
    log,
    guidance: mode === "guided" ? bundle.guided_steps : null,
    debrief,
  };
}

// ---------------------------------------------------------------------------
// 4. Generic Interactive Rehearsal Engine (44 SVG-schematic bench protocols)
// ---------------------------------------------------------------------------

const TERMINAL_ACTION_RE =
  /^(?:submit|finish|complete|end|close_session|file_|report_out_of_service|record_final|finalize)/i;

function replayGenericProtocol(
  bundle: StaticBenchProtocolBundle,
  seed: number,
  mode: "guided" | "practice",
  actions: BenchAction[],
): BenchRun {
  const actionSpecs = new Map(bundle.protocol.actions.map((a) => [a.name, a]));
  const lastActionName =
    bundle.protocol.actions[bundle.protocol.actions.length - 1]?.name ?? "";
  let clock = 0;
  let finished = false;
  const log: BenchRun["log"] = [];
  const takenNames = new Set<string>();

  for (let index = 0; index < actions.length; index += 1) {
    const action = actions[index];
    if (finished) {
      throw new BenchActionRejectedError(
        `Action ${index + 1} (${action.name}): This run has finished; start a new run to practise again`,
        index,
      );
    }
    const spec = actionSpecs.get(action.name);
    if (!spec) {
      throw new BenchActionRejectedError(
        `Action ${index + 1} (${action.name}): Unknown action`,
        index,
      );
    }
    let clean: Record<string, BenchParamValue>;
    try {
      clean = checkParameters(spec, action.params ?? {});
    } catch (err) {
      throw new BenchActionRejectedError(
        `Action ${index + 1} (${action.name}): ${(err as Error).message}`,
        index,
      );
    }
    takenNames.add(action.name);
    clock += 1.5;

    const paramSummary = Object.entries(clean)
      .map(([k, v]) => `${k}=${String(v)}`)
      .join(", ");
    const events: BenchEvent[] = [
      {
        kind: "info",
        text: paramSummary
          ? `${spec.label} (${paramSummary}).`
          : `${spec.label}.`,
        data: { ...clean },
      },
    ];

    if (
      TERMINAL_ACTION_RE.test(action.name) ||
      (action.name === lastActionName && lastActionName.includes("submit"))
    ) {
      finished = true;
      events.push({
        kind: "readout",
        text: "Rehearsal run submitted for checkpoint review.",
        data: { seed },
      });
    }

    log.push({
      index,
      name: action.name,
      label: spec.label,
      params: action.params ?? {},
      clock_minutes: Math.round(clock * 100) / 100,
      events,
    });
  }

  // Preserve authentic initial panels exported from the protocol model so all
  // 47 lazy SVG BenchSchematic renderers stay fully populated.
  const panels: BenchRun["panels"] = bundle.initial_panels.map((panel) => ({
    title: panel.title,
    rows: panel.rows.map(([k, v]) => [k, v]),
  }));
  if (log.length > 0) {
    panels.push({
      title: "Static demo session log",
      rows: [
        ["Actions performed", String(log.length)],
        ["Last action", log[log.length - 1].label],
        [
          "Simulation scope",
          "Interactive protocol rehearsal in browser; run the local FastAPI backend for full hidden-fault physics.",
        ],
      ],
    });
  }

  let debrief: BenchRun["debrief"] = null;
  if (finished) {
    const evals: Record<string, [boolean | null, string]> = {};
    for (const cp of bundle.checkpoints) {
      evals[cp.id] = [
        null,
        `Rehearsal completed (${takenNames.size} distinct action type(s) executed). Run the local FastAPI backend for hidden-fault physics evaluation of this checkpoint.`,
      ];
    }
    debrief = buildDebrief(
      bundle,
      evals,
      [
        `Static GitHub Pages Demo executed ${log.length} validated action(s) with deterministic seed ${seed}.`,
        "Full hidden-variable physics models for all 47 bench protocols run locally via FastAPI (`docker compose up`).",
      ],
      "Formative static demo rehearsal only. Full hidden-fault physics debriefs run on the local FastAPI backend.",
    );
  }

  return {
    protocol_id: bundle.protocol.id,
    protocol_version: bundle.protocol.version,
    seed,
    mode,
    finished,
    clock_minutes: Math.round(clock * 100) / 100,
    panels,
    log,
    guidance: mode === "guided" ? bundle.guided_steps : null,
    debrief,
  };
}

export function replayStaticBench(
  bundle: StaticBenchProtocolBundle,
  seed: number,
  mode: "guided" | "practice",
  actions: BenchAction[],
): BenchRun {
  if (actions.length > 400) {
    throw new BenchActionRejectedError("A run is limited to 400 actions");
  }
  switch (bundle.protocol.id) {
    case "micropipette-gravimetric-verification":
      return replayPipette(bundle, seed, mode, actions);
    case "aseptic-medium-change-with-hidden-contamination":
      return replayAseptic(bundle, seed, mode, actions);
    case "hemocytometer-cell-count-viability":
      return replayHemocytometer(bundle, seed, mode, actions);
    default:
      return replayGenericProtocol(bundle, seed, mode, actions);
  }
}
