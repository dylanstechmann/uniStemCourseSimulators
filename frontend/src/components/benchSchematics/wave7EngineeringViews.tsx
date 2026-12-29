import type { BenchRun } from "../../types";
import {
  adaptiveThemeStroke,
  booleanField,
  latestActionEntry,
  numericField,
  panelMap,
  parseFirstNumber,
  stringField,
  themeFill,
  themeInk,
  type BadgeState,
  type SchematicView,
  type StatusBadge,
} from "./shared";

function parseCommaInt(text: string | undefined): number | null {
  if (!text) return null;
  const match = text.match(/\d[\d,]*/);
  if (!match) return null;
  const parsed = Number(match[0].replace(/,/g, ""));
  return Number.isFinite(parsed) ? parsed : null;
}

/* 1. RP-HPLC Van Deemter & Column/Detector Triage --------------------------- */

export function buildHplcView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic RP-HPLC bench");
  const purged = bench.get("Degasser & pump purge") === "completed";
  const flowRaw = bench.get("Mobile-phase flow rate") ?? "0.00 mL/min";
  const flow = parseFirstNumber(flowRaw) ?? 0;
  const baselineChecked = bench.get("Pressure stability checked") === "yes";
  const sstInjected = bench.get("SST chromatogram injected") === "yes";
  const dilutionChecked = bench.get("2× dilution linearity check") === "yes";
  const vdRaw = bench.get("Van Deemter H(u) probed") ?? "no";
  const vdProbes = parseFirstNumber(vdRaw) ?? 0;
  const standby = (bench.get("Standby shutdown") ?? "no").startsWith("engaged");

  const bpEntry = latestActionEntry(run.log, "check_baseline_and_pressure");
  const bpEvent = bpEntry?.events.find((e) => e.kind === "readout");
  const bpText = bpEvent?.text ?? "";
  const pressureBar = numericField(bpEvent?.data, "pressure_bar");
  const rippleBar = numericField(bpEvent?.data, "ripple_bar");
  const driftMau = numericField(bpEvent?.data, "baseline_drift_mau_min");

  const sstEntry = latestActionEntry(run.log, "inject_sst_standard");
  const sstEvent = sstEntry?.events.find((e) => e.kind === "readout");
  const sstText = sstEvent?.text ?? "";
  const trMin = numericField(sstEvent?.data, "tr_min");
  const platesN = numericField(sstEvent?.data, "plates_n");
  const rs = numericField(sstEvent?.data, "resolution_rs");
  const tf = numericField(sstEvent?.data, "tailing_tf");
  const peakAu = numericField(sstEvent?.data, "peak_au");
  const peakShape = stringField(sstEvent?.data, "peak_shape") ?? "";

  const dilEntry = latestActionEntry(run.log, "run_twofold_dilution_check");
  const dilEvent = dilEntry?.events.find((e) => e.kind === "readout");
  const dilText = dilEvent?.text ?? "";
  const areaRatio = numericField(dilEvent?.data, "area_ratio");
  const dilLinear = booleanField(dilEvent?.data, "linear");

  const flowOverCap = flow > 1.5;
  const flowState: BadgeState = flowOverCap
    ? "alert"
    : flow > 0 && !purged
      ? "warn"
      : purged || standby
        ? "ok"
        : "neutral";

  const rippleAlert =
    (rippleBar !== null && rippleBar >= 5) || bpText.includes("UNSTABLE");
  const rippleWarn =
    !rippleAlert && rippleBar !== null && rippleBar > 3 && rippleBar < 5;
  const bpState: BadgeState = !baselineChecked
    ? "neutral"
    : rippleAlert
      ? "alert"
      : rippleWarn
        ? "warn"
        : "ok";

  const dilFail =
    dilutionChecked &&
    (dilLinear === false ||
      (areaRatio !== null && areaRatio < 1.85) ||
      dilText.includes("NON-LINEAR"));
  const dilState: BadgeState = !dilutionChecked
    ? "neutral"
    : dilFail
      ? "alert"
      : "ok";

  const saturatedPeak =
    (peakAu !== null && peakAu >= 1.8) ||
    (areaRatio !== null && areaRatio < 1.75) ||
    dilLinear === false ||
    peakShape.includes("flattened") ||
    sstText.includes("flattened");
  const frontingPeak =
    (tf !== null && tf < 0.8) ||
    (rs !== null && rs < 1.5) ||
    peakShape.includes("fronting") ||
    sstText.includes("fronting");
  const noisyPeak =
    rippleAlert ||
    peakShape.includes("drifting") ||
    sstText.includes("drifting");

  let traceKind: "standby" | "clean" | "fronting" | "saturated" | "noisy" =
    "standby";
  let traceLabel = "Inject SST to view chromatogram";
  if (sstInjected) {
    if (saturatedPeak) {
      traceKind = "saturated";
      traceLabel =
        peakAu !== null
          ? `Flat-top ceiling (${peakAu.toFixed(2)} AU)`
          : "Flat-top ceiling (~1.92 AU)";
    } else if (frontingPeak) {
      traceKind = "fronting";
      traceLabel =
        tf !== null
          ? `Fronting/split peak (Tf ${tf.toFixed(2)})`
          : "Fronting/split peak (void)";
    } else if (noisyPeak) {
      traceKind = "noisy";
      traceLabel =
        rippleBar !== null
          ? `Drifting peak (±${rippleBar.toFixed(1)} bar)`
          : "Noisy drifting peak";
    } else {
      traceKind = "clean";
      traceLabel =
        peakAu !== null
          ? `Clean Gaussian (${peakAu.toFixed(2)} AU)`
          : "Clean Gaussian peak";
    }
  }

  const sstState: BadgeState = !sstInjected
    ? "neutral"
    : traceKind === "clean"
      ? "ok"
      : "alert";
  const columnState: BadgeState = flowOverCap
    ? "alert"
    : traceKind === "fronting"
      ? "alert"
      : sstInjected && traceKind === "clean"
        ? "ok"
        : "neutral";

  const badges: StatusBadge[] = [
    {
      label: flowOverCap
        ? `Flow: ${flow.toFixed(2)} mL/min (OVER 1.5 CAP)`
        : standby
          ? "Flow: 0.00 mL/min (standby)"
          : `Flow: ${flow.toFixed(2)} mL/min (${purged ? "purged" : "not purged"})`,
      state: flowState,
    },
    {
      label: !baselineChecked
        ? "Backpressure: not checked"
        : pressureBar !== null && rippleBar !== null
          ? `Pressure: ${pressureBar.toFixed(1)} bar (±${rippleBar.toFixed(1)} bar${rippleAlert ? " RIPPLE" : ""})`
          : `Pressure: ${rippleAlert ? "UNSTABLE" : "steady"}`,
      state: bpState,
    },
    {
      label: !sstInjected
        ? "SST peak: not injected"
        : rs !== null && tf !== null
          ? `SST: Rs ${rs.toFixed(2)}, Tf ${tf.toFixed(2)}${traceKind === "fronting" ? " (FRONTING)" : traceKind === "saturated" ? " (FLAT-TOP)" : traceKind === "noisy" ? " (DRIFT)" : ""}`
          : `SST: ${traceLabel}`,
      state: sstState,
    },
    {
      label: !dilutionChecked
        ? "2× linearity: not checked"
        : areaRatio !== null
          ? `2× linearity: ${areaRatio.toFixed(2)}×${dilFail ? " (SATURATED)" : " (linear)"}`
          : `2× linearity: ${dilFail ? "NON-LINEAR" : "linear"}`,
      state: dilState,
    },
  ];

  // Synthetic UV chromatogram polyline: plot x=402..602 (w=200), baseline y=138, ceiling y=64
  const tracePts: string[] = [];
  const xStart = 402;
  const plotW = 200;
  const baseY = 138;
  for (let i = 0; i <= 84; i += 1) {
    const u = i / 84;
    const x = xStart + u * plotW;
    let y = baseY;
    if (traceKind === "clean") {
      const peak = 56 * Math.exp(-0.5 * ((u - 0.52) / 0.055) ** 2);
      y = baseY - peak;
    } else if (traceKind === "fronting") {
      const shoulder = 32 * Math.exp(-0.5 * ((u - 0.37) / 0.068) ** 2);
      const main = 44 * Math.exp(-0.5 * ((u - 0.52) / 0.052) ** 2);
      y = baseY - (shoulder + main);
    } else if (traceKind === "saturated") {
      const rawPeak = 138 * Math.exp(-0.5 * ((u - 0.52) / 0.075) ** 2);
      y = baseY - Math.min(74, rawPeak);
    } else if (traceKind === "noisy") {
      const drift = -9 * u;
      const ripple = 4.2 * Math.sin(u * 26 * Math.PI);
      const peak = 46 * Math.exp(-0.5 * ((u - 0.62) / 0.078) ** 2);
      y = Math.min(144, Math.max(54, baseY + drift + ripple - peak));
    }
    tracePts.push(`${x.toFixed(1)},${y.toFixed(1)}`);
  }

  const svg = (
    <>
      {/* Left: Pump & Degasser block */}
      <rect
        x="16"
        y="22"
        width="156"
        height="176"
        rx="8"
        fill={themeFill(bpState === "alert" ? "alert" : flowState)}
        stroke={adaptiveThemeStroke(bpState === "alert" ? "alert" : flowState)}
        strokeWidth="1.6"
      />
      <text
        x="94"
        y="41"
        textAnchor="middle"
        fontSize="11.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Pump & Degasser
      </text>
      <rect
        x="28"
        y="50"
        width="132"
        height="26"
        rx="4"
        fill={purged ? "var(--ok-bg)" : "var(--paper)"}
        stroke={purged ? "var(--pine)" : "var(--graph-border)"}
      />
      <text
        x="94"
        y="67"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill={purged ? "var(--ok-ink)" : "var(--muted)"}
      >
        {purged ? "Degasser: Purged" : "Degasser: Not purged"}
      </text>
      <rect
        x="28"
        y="84"
        width="132"
        height="38"
        rx="4"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(flowState)}
      />
      <text
        x="94"
        y="102"
        textAnchor="middle"
        fontSize="12"
        fontWeight="700"
        fill={
          flowOverCap
            ? "var(--alert-ink)"
            : flow > 0
              ? "var(--ok-ink)"
              : "var(--muted)"
        }
      >
        {flow.toFixed(2)} mL/min
      </text>
      <text x="94" y="116" textAnchor="middle" fontSize="9" fill="var(--muted)">
        Safe cap ≤ 1.50 mL/min
      </text>
      <text
        x="28"
        y="142"
        fontSize="10"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        P:{" "}
        {pressureBar !== null
          ? `${pressureBar.toFixed(1)} bar`
          : baselineChecked
            ? "checked"
            : "unchecked"}
      </text>
      <text
        x="28"
        y="159"
        fontSize="10"
        fontWeight="700"
        fill={themeInk(bpState)}
      >
        Ripple:{" "}
        {rippleBar !== null
          ? `±${rippleBar.toFixed(1)} bar${rippleAlert ? "!" : ""}`
          : "pending"}
      </text>
      <text x="28" y="177" fontSize="9.5" fill="var(--muted)">
        {driftMau !== null
          ? `Drift: ${driftMau.toFixed(2)} mAU/min`
          : standby
            ? "Standby engaged"
            : "Limit ≤ 3.0 bar"}
      </text>

      {/* Tubing: Pump -> C18 Column */}
      <line
        x1="172"
        y1="102"
        x2="196"
        y2="102"
        stroke={adaptiveThemeStroke(flowState)}
        strokeWidth="2.5"
      />
      <polygon
        points="192,98 199,102 192,106"
        fill={adaptiveThemeStroke(flowState)}
      />

      {/* Center: C18 Column Cartridge */}
      <rect
        x="198"
        y="22"
        width="144"
        height="176"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(columnState)}
        strokeWidth="1.6"
      />
      <text
        x="270"
        y="41"
        textAnchor="middle"
        fontSize="11.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        C18 Column
      </text>
      <text
        x="270"
        y="55"
        textAnchor="middle"
        fontSize="9.5"
        fill="var(--muted)"
      >
        150 × 4.6 mm · 5 µm
      </text>
      {/* End fittings + packed silica cartridge */}
      <rect
        x="210"
        y="92"
        width="8"
        height="20"
        rx="2"
        fill="var(--graph-axis)"
      />
      <rect
        x="322"
        y="92"
        width="8"
        height="20"
        rx="2"
        fill="var(--graph-axis)"
      />
      <rect
        x="218"
        y="76"
        width="104"
        height="52"
        rx="6"
        fill={themeFill(columnState)}
        stroke={adaptiveThemeStroke(columnState)}
        strokeWidth="1.8"
      />
      {/* Bed packing texture or channeling void indicator */}
      {traceKind === "fronting" ? (
        <>
          <rect
            x="220"
            y="78"
            width="24"
            height="48"
            rx="4"
            fill="var(--alert-bg)"
            stroke="var(--legend-secondary)"
            strokeDasharray="3 2"
          />
          <text
            x="232"
            y="106"
            textAnchor="middle"
            fontSize="8.5"
            fontWeight="700"
            fill="var(--alert-ink)"
          >
            VOID
          </text>
          <text
            x="282"
            y="106"
            textAnchor="middle"
            fontSize="9.5"
            fontWeight="700"
            fill="var(--alert-ink)"
          >
            Channeling
          </text>
        </>
      ) : (
        <>
          <line
            x1="236"
            y1="84"
            x2="236"
            y2="120"
            stroke="var(--graph-border)"
            strokeDasharray="2 3"
          />
          <line
            x1="270"
            y1="84"
            x2="270"
            y2="120"
            stroke="var(--graph-border)"
            strokeDasharray="2 3"
          />
          <line
            x1="304"
            y1="84"
            x2="304"
            y2="120"
            stroke="var(--graph-border)"
            strokeDasharray="2 3"
          />
          <text
            x="270"
            y="106"
            textAnchor="middle"
            fontSize="10"
            fontWeight="700"
            fill="var(--graph-text)"
          >
            {flowOverCap ? "OVERPRESSURE" : "C18 Silica Bed"}
          </text>
        </>
      )}
      <text
        x="270"
        y="148"
        textAnchor="middle"
        fontSize="10"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        N: {platesN !== null ? platesN.toLocaleString() : "—"} plates
      </text>
      <text
        x="270"
        y="165"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill={themeInk(sstState)}
      >
        Rs {rs !== null ? rs.toFixed(2) : "—"} · Tf{" "}
        {tf !== null ? tf.toFixed(2) : "—"}
      </text>
      <text
        x="270"
        y="183"
        textAnchor="middle"
        fontSize="9.5"
        fill="var(--muted)"
      >
        H(u) probes: {vdProbes}
      </text>

      {/* Tubing: Column -> UV Detector */}
      <line
        x1="342"
        y1="102"
        x2="364"
        y2="102"
        stroke={adaptiveThemeStroke(columnState)}
        strokeWidth="2.5"
      />
      <polygon
        points="360,98 367,102 360,106"
        fill={adaptiveThemeStroke(columnState)}
      />

      {/* Right: UV Detector & Live Synthetic Chromatogram */}
      <rect
        x="366"
        y="22"
        width="258"
        height="176"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          traceKind === "clean"
            ? "ok"
            : traceKind === "standby"
              ? "neutral"
              : "alert",
        )}
        strokeWidth="1.8"
      />
      <text
        x="495"
        y="40"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        UV 254 nm Detector & Chromatogram
      </text>
      <rect
        x="378"
        y="48"
        width="234"
        height="100"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      {/* Ceiling reference line near 1.92 AU */}
      <line
        x1="400"
        y1="64"
        x2="606"
        y2="64"
        stroke={
          traceKind === "saturated"
            ? "var(--legend-secondary)"
            : "var(--graph-grid)"
        }
        strokeDasharray="4 3"
      />
      <line
        x1="400"
        y1="101"
        x2="606"
        y2="101"
        stroke="var(--graph-grid)"
        strokeDasharray="3 3"
      />
      <line x1="400" y1="138" x2="606" y2="138" stroke="var(--graph-axis)" />
      <text x="382" y="67" fontSize="8" fill="var(--muted)">
        1.9
      </text>
      <text x="382" y="104" fontSize="8" fill="var(--muted)">
        1.0
      </text>
      <text x="382" y="141" fontSize="8" fill="var(--muted)">
        0.0
      </text>
      <polyline
        points={tracePts.join(" ")}
        fill="none"
        stroke={
          traceKind === "clean"
            ? "var(--pine)"
            : traceKind === "standby"
              ? "var(--muted)"
              : "var(--legend-secondary)"
        }
        strokeWidth={traceKind === "standby" ? "1.4" : "2.2"}
        strokeDasharray={traceKind === "standby" ? "5 4" : undefined}
      />
      <text
        x="495"
        y="168"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill={
          traceKind === "clean"
            ? "var(--ok-ink)"
            : traceKind === "standby"
              ? "var(--graph-text)"
              : "var(--alert-ink)"
        }
      >
        {traceLabel}
      </text>
      <text
        x="495"
        y="186"
        textAnchor="middle"
        fontSize="9.5"
        fill="var(--muted)"
      >
        tR: {trMin !== null ? `${trMin.toFixed(2)} min` : "—"} · 2× ratio:{" "}
        {areaRatio !== null ? `${areaRatio.toFixed(2)}×` : "not run"}
      </text>
    </>
  );

  return {
    heading: "Synthetic RP-HPLC column & UV chromatogram schematic",
    caption:
      "Mirrors degasser purge, mobile-phase flow, backpressure ripple, C18 bed status, SST chromatogram trace, and 2× UV linearity readouts.",
    badges,
    svg,
  };
}

/* 2. ddPCR Vector Titer & Contamination Triage ------------------------------ */

export function buildDdpcrView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic ddPCR vector QC bench");
  const prePcrVerified = bench.get("Pre-PCR zone & NTC check") === "verified";
  const dropletsGenerated = bench.get("Emulsion droplets generated") === "yes";
  const qcRow = bench.get("Droplet QC & NTC read") ?? "no";
  const dropletQcRead = qcRow !== "no";
  const sampleRow = bench.get("Sample Poisson λ read") ?? "no";
  const sampleLambdaRead = sampleRow !== "no";
  const redilRow = bench.get("10× re-dilution diagnostic") ?? "not run";
  const redilChecked = redilRow !== "not run";
  const uvRow = bench.get("UV A260/A280 cross-check") ?? "not run";
  const uvChecked = uvRow !== "not run";
  const plateSealed = bench.get("Post-PCR plate sealed") === "yes";

  const qcEntry = latestActionEntry(run.log, "read_droplet_qc_and_ntc");
  const qcEvent = qcEntry?.events.find((e) => e.kind === "readout");
  const sampleEntry = latestActionEntry(run.log, "read_sample_channel_lambda");
  const sampleEvent = sampleEntry?.events.find((e) => e.kind === "readout");
  const uvEntry = latestActionEntry(run.log, "measure_uv_a260_a280");
  const uvEvent = uvEntry?.events.find((e) => e.kind === "readout");

  const nMatch = qcRow.match(/N=([\d,]+)/);
  const ntcMatch = qcRow.match(/NTC=(\d+)/);
  const acceptedDroplets =
    numericField(qcEvent?.data, "accepted_droplets") ??
    numericField(sampleEvent?.data, "accepted_droplets") ??
    (nMatch ? parseCommaInt(nMatch[1]) : null);
  const ntcPos =
    numericField(qcEvent?.data, "ntc_positive_droplets") ??
    (ntcMatch ? Number(ntcMatch[1]) : null);

  const sampleSaturatedFlag =
    booleanField(sampleEvent?.data, "saturated") ??
    sampleRow.includes("SATURATED");
  const lambdaFromRowMatch = sampleRow.match(/λ\s*=\s*(\d+(?:\.\d+)?)/);
  const sampleLambda =
    numericField(sampleEvent?.data, "lambda_copies_per_droplet") ??
    (lambdaFromRowMatch ? Number(lambdaFromRowMatch[1]) : null);
  const isSaturated =
    sampleLambdaRead &&
    (sampleSaturatedFlag || (sampleLambda !== null && sampleLambda > 4.5));

  const uvRatio =
    numericField(uvEvent?.data, "a260_a280") ??
    (uvChecked ? parseFirstNumber(uvRow.replace("A260/A280", "")) : null);

  const countFail =
    (acceptedDroplets !== null && acceptedDroplets < 10000) ||
    /N=[\d,]+\s*\(FAIL\)/.test(qcRow);
  const ntcFail =
    (ntcPos !== null && ntcPos > 2) || /NTC=\d+\s*\(FAIL\)/.test(qcRow);

  const prePcrNtcState: BadgeState =
    !prePcrVerified && !dropletQcRead
      ? "neutral"
      : dropletQcRead && ntcFail
        ? "alert"
        : dropletQcRead && !prePcrVerified
          ? "warn"
          : "ok";
  const countState: BadgeState =
    acceptedDroplets === null && !dropletQcRead
      ? "neutral"
      : countFail
        ? "alert"
        : "ok";
  const lambdaState: BadgeState = !sampleLambdaRead
    ? "neutral"
    : isSaturated
      ? "alert"
      : "ok";
  const uvSealState: BadgeState = !uvChecked && !plateSealed ? "neutral" : "ok";

  const badges: StatusBadge[] = [
    {
      label:
        !prePcrVerified && !dropletQcRead
          ? "Pre-PCR / NTC: not checked"
          : dropletQcRead && ntcFail
            ? `NTC: ${ntcPos ?? ">2"} pos (CARRYOVER)`
            : dropletQcRead
              ? `Pre-PCR ${prePcrVerified ? "OK" : "skipped"} · NTC: ${ntcPos ?? 0} pos`
              : "Pre-PCR: verified · NTC pending",
      state: prePcrNtcState,
    },
    {
      label:
        acceptedDroplets !== null
          ? `Droplets: ${acceptedDroplets.toLocaleString()} (${countFail ? "< 10,000 FAIL" : "≥ 10,000 PASS"})`
          : dropletsGenerated
            ? "Droplet count: generated (unread)"
            : "Droplet count: not read",
      state: countState,
    },
    {
      label: !sampleLambdaRead
        ? "Sample λ: not read"
        : isSaturated
          ? `Sample λ: ${sampleLambda !== null ? sampleLambda.toFixed(2) : "> 5.5"} (SATURATED)`
          : sampleLambda !== null
            ? `Sample λ: ${sampleLambda.toFixed(2)} copies/drop`
            : "Sample λ: read",
      state: lambdaState,
    },
    {
      label:
        !uvChecked && !plateSealed
          ? "UV / Seal: pending"
          : `${uvRatio !== null ? `A260/A280 ${uvRatio.toFixed(2)}` : "UV pending"} · ${plateSealed ? "Plate sealed" : "Unsealed"}`,
      state: uvSealState,
    },
  ];

  // Progress bar for N vs 10,000 QC threshold (0..20,000 scale, 10k mark at 50%)
  const barTrackW = 152;
  const fillFraction =
    acceptedDroplets !== null
      ? Math.max(0.04, Math.min(1, acceptedDroplets / 20000))
      : 0;
  const barFillW = fillFraction * barTrackW;

  // Deterministic synthetic 1D fluorescence cluster dot layouts
  const samplePosDots: [number, number][] = [];
  const sampleNegDots: [number, number][] = [];
  if (sampleLambdaRead) {
    if (isSaturated) {
      for (let i = 0; i < 40; i += 1) {
        const dx = 256 + ((i * 23) % 204);
        const dy = 56 + ((i * 7) % 20);
        samplePosDots.push([dx, dy]);
      }
      sampleNegDots.push([358, 140]);
    } else if (countFail) {
      for (let i = 0; i < 7; i += 1) {
        samplePosDots.push([268 + i * 28, 66 + ((i * 5) % 12)]);
      }
      for (let i = 0; i < 5; i += 1) {
        sampleNegDots.push([278 + i * 36, 132 + ((i * 3) % 12)]);
      }
    } else {
      for (let i = 0; i < 28; i += 1) {
        const dx = 256 + ((i * 29) % 204);
        const dy = 62 + ((i * 5) % 16);
        samplePosDots.push([dx, dy]);
      }
      for (let i = 0; i < 14; i += 1) {
        const dx = 260 + ((i * 31) % 196);
        const dy = 130 + ((i * 5) % 14);
        sampleNegDots.push([dx, dy]);
      }
    }
  }

  const ntcNegDots: [number, number][] = [];
  const ntcBleedDots: [number, number][] = [];
  if (dropletQcRead) {
    const negCount = countFail ? 6 : 14;
    for (let i = 0; i < negCount; i += 1) {
      ntcNegDots.push([486 + ((i * 19) % 110), 131 + ((i * 5) % 14)]);
    }
    if (ntcFail) {
      for (let i = 0; i < 10; i += 1) {
        ntcBleedDots.push([490 + ((i * 23) % 102), 62 + ((i * 7) % 20)]);
      }
    }
  }

  const redilSummary = redilChecked
    ? redilRow.length > 44
      ? `${redilRow.slice(0, 44)}…`
      : redilRow
    : "not run";

  const svg = (
    <>
      {/* Left: Pre-PCR & Droplet Generator Stage */}
      <rect
        x="16"
        y="22"
        width="178"
        height="176"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          countState === "alert" ? "alert" : prePcrNtcState,
        )}
        strokeWidth="1.6"
      />
      <text
        x="105"
        y="41"
        textAnchor="middle"
        fontSize="11.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Pre-PCR & Generator
      </text>
      <rect
        x="28"
        y="50"
        width="154"
        height="26"
        rx="4"
        fill={prePcrVerified ? "var(--ok-bg)" : "var(--wash)"}
        stroke={prePcrVerified ? "var(--pine)" : "var(--graph-border)"}
      />
      <text
        x="105"
        y="67"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill={prePcrVerified ? "var(--ok-ink)" : "var(--muted)"}
      >
        Pre-PCR zone: {prePcrVerified ? "Verified" : "Not checked"}
      </text>
      <rect
        x="28"
        y="83"
        width="154"
        height="26"
        rx="4"
        fill={dropletsGenerated ? "var(--ok-bg)" : "var(--wash)"}
        stroke={dropletsGenerated ? "var(--pine)" : "var(--graph-border)"}
      />
      <text
        x="105"
        y="100"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill={dropletsGenerated ? "var(--ok-ink)" : "var(--muted)"}
      >
        Emulsion: {dropletsGenerated ? "Generated" : "Idle"}
      </text>

      {/* Accepted-droplet progress bar (N vs 10,000 gate) */}
      <text
        x="28"
        y="128"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Accepted N
      </text>
      <text
        x="182"
        y="128"
        textAnchor="end"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(countState)}
      >
        {acceptedDroplets !== null ? acceptedDroplets.toLocaleString() : "—"}
      </text>
      <rect
        x="28"
        y="134"
        width={barTrackW}
        height="14"
        rx="3"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {acceptedDroplets !== null && (
        <rect
          x="29"
          y="135"
          width={Math.max(2, barFillW - 2)}
          height="12"
          rx="2"
          fill={adaptiveThemeStroke(countState)}
        />
      )}
      {/* 10,000 QC threshold marker at 50% (x=104) */}
      <line
        x1="104"
        y1="131"
        x2="104"
        y2="152"
        stroke="var(--graph-axis)"
        strokeWidth="1.5"
        strokeDasharray="3 2"
      />
      <text
        x="104"
        y="163"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="600"
        fill="var(--muted)"
      >
        10,000 QC gate
      </text>

      <text
        x="105"
        y="185"
        textAnchor="middle"
        fontSize="9.5"
        fill="var(--muted)"
      >
        UV: {uvRatio !== null ? uvRatio.toFixed(2) : "—"} ·{" "}
        {plateSealed ? "Plate sealed" : "Unsealed"}
      </text>

      {/* Arrow into optical droplet reader */}
      <line
        x1="194"
        y1="104"
        x2="212"
        y2="104"
        stroke={adaptiveThemeStroke(countState)}
        strokeWidth="2.2"
      />
      <polygon
        points="208,100 215,104 208,108"
        fill={adaptiveThemeStroke(countState)}
      />

      {/* Right: 1D Fluorescence Amplitude Cluster Plot */}
      <rect
        x="216"
        y="22"
        width="408"
        height="176"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          isSaturated || ntcFail
            ? "alert"
            : countFail
              ? "warn"
              : dropletQcRead && sampleLambdaRead
                ? "ok"
                : "neutral",
        )}
        strokeWidth="1.8"
      />
      <text
        x="420"
        y="39"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        1D Fluorescence Amplitude Cluster Plot
      </text>
      <rect
        x="244"
        y="47"
        width="366"
        height="108"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      {/* Lane divider between Sample (left) and NTC (right) */}
      <line
        x1="474"
        y1="47"
        x2="474"
        y2="155"
        stroke="var(--graph-border)"
        strokeDasharray="3 3"
      />
      {/* Fluorescence threshold line */}
      <line
        x1="244"
        y1="105"
        x2="610"
        y2="105"
        stroke="var(--graph-axis)"
        strokeDasharray="4 3"
      />
      <text
        x="239"
        y="74"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="600"
        fill="var(--muted)"
      >
        Pos
      </text>
      <text
        x="239"
        y="140"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="600"
        fill="var(--muted)"
      >
        Neg
      </text>
      <text
        x="359"
        y="57"
        textAnchor="middle"
        fontSize="8.5"
        fill="var(--muted)"
      >
        Sample Well (1e4×)
      </text>
      <text
        x="542"
        y="57"
        textAnchor="middle"
        fontSize="8.5"
        fill="var(--muted)"
      >
        NTC Well
      </text>

      {!dropletQcRead && !sampleLambdaRead ? (
        <text
          x="427"
          y="101"
          textAnchor="middle"
          fontSize="10"
          fill="var(--muted)"
        >
          Read droplet QC & sample channel to view clusters
        </text>
      ) : (
        <>
          {sampleLambdaRead ? (
            <>
              {samplePosDots.map(([cx, cy], idx) => (
                <circle
                  key={`sp-${idx}`}
                  cx={cx}
                  cy={cy}
                  r="2.4"
                  fill={
                    isSaturated
                      ? "var(--legend-secondary)"
                      : countFail
                        ? "var(--warn-ink)"
                        : "var(--pine)"
                  }
                />
              ))}
              {sampleNegDots.map(([cx, cy], idx) => (
                <circle
                  key={`sn-${idx}`}
                  cx={cx}
                  cy={cy}
                  r="2.4"
                  fill="var(--legend-tertiary)"
                />
              ))}
              {isSaturated && (
                <text
                  x="359"
                  y="94"
                  textAnchor="middle"
                  fontSize="9.5"
                  fontWeight="700"
                  fill="var(--alert-ink)"
                >
                  SATURATED (&gt;99.5% pos)
                </text>
              )}
              {!isSaturated && countFail && (
                <text
                  x="359"
                  y="96"
                  textAnchor="middle"
                  fontSize="9.5"
                  fontWeight="700"
                  fill="var(--warn-ink)"
                >
                  SPARSE (N &lt; 10,000)
                </text>
              )}
            </>
          ) : (
            <text
              x="359"
              y="98"
              textAnchor="middle"
              fontSize="9.5"
              fill="var(--muted)"
            >
              Sample unread
            </text>
          )}

          {dropletQcRead ? (
            <>
              {ntcNegDots.map(([cx, cy], idx) => (
                <circle
                  key={`nn-${idx}`}
                  cx={cx}
                  cy={cy}
                  r="2.3"
                  fill="var(--legend-tertiary)"
                />
              ))}
              {ntcBleedDots.map(([cx, cy], idx) => (
                <circle
                  key={`nb-${idx}`}
                  cx={cx}
                  cy={cy}
                  r="2.6"
                  fill="var(--legend-secondary)"
                />
              ))}
              {ntcFail ? (
                <text
                  x="542"
                  y="96"
                  textAnchor="middle"
                  fontSize="9"
                  fontWeight="700"
                  fill="var(--alert-ink)"
                >
                  BLEED! ({ntcPos ?? ">2"})
                </text>
              ) : (
                <text
                  x="542"
                  y="96"
                  textAnchor="middle"
                  fontSize="9"
                  fill="var(--ok-ink)"
                >
                  NTC clean (0–2)
                </text>
              )}
            </>
          ) : (
            <text
              x="542"
              y="98"
              textAnchor="middle"
              fontSize="9.5"
              fill="var(--muted)"
            >
              NTC unread
            </text>
          )}
        </>
      )}

      <text
        x="244"
        y="173"
        fontSize="10"
        fontWeight="700"
        fill={
          isSaturated
            ? "var(--alert-ink)"
            : sampleLambdaRead
              ? "var(--ok-ink)"
              : "var(--muted)"
        }
      >
        Sample:{" "}
        {!sampleLambdaRead
          ? "unread"
          : isSaturated
            ? "λ > 5.5 SATURATED"
            : sampleLambda !== null
              ? `λ = ${sampleLambda.toFixed(2)}`
              : "read"}
      </text>
      <text
        x="610"
        y="173"
        textAnchor="end"
        fontSize="10"
        fontWeight="700"
        fill={
          ntcFail
            ? "var(--alert-ink)"
            : dropletQcRead
              ? "var(--ok-ink)"
              : "var(--muted)"
        }
      >
        NTC:{" "}
        {!dropletQcRead
          ? "unread"
          : ntcFail
            ? `${ntcPos ?? ">2"} pos FAIL`
            : `${ntcPos ?? 0} pos PASS`}
      </text>
      <text x="244" y="189" fontSize="9" fill="var(--muted)">
        10× re-dil: {redilSummary}
      </text>
    </>
  );

  return {
    heading: "Synthetic ddPCR droplet cluster & QC schematic",
    caption:
      "Tracks pre-PCR verification, accepted-droplet count against the 10,000 QC gate, NTC carryover bleed, Poisson λ cluster occupancy, and plate sealing.",
    badges,
    svg,
  };
}

/* 3. Tensile Dogbone, 0°/45°/90° Rosette & Mohr Circle Triage --------------- */

export function buildTensileRosetteView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic tensile & rosette bench");
  const bridgesZeroed = (
    bench.get("Bridges zeroed & geometry logged") ?? "no"
  ).startsWith("yes");
  const thermalHoldDone = bench.get("Zero-load thermal hold") === "completed";
  const loadRaw =
    bench.get("Applied tensile load") ?? "0.00 kN (safe elastic cap ≤ 5.5 kN)";
  const loadKn = parseFirstNumber(loadRaw) ?? 0;
  const capMatch = loadRaw.match(/≤\s*(\d+(?:\.\d+)?)/);
  const loadCap = capMatch ? Number(capMatch[1]) : 5.5;
  const rosetteRead = bench.get("Rosette & extensometer read") === "yes";
  const unloadChecked = bench.get("Unload hysteresis checked") === "yes";

  const thermalEntry = latestActionEntry(run.log, "run_zero_load_thermal_hold");
  const thermalEvent = thermalEntry?.events.find((e) => e.kind === "readout");
  const thermalText = thermalEvent?.text ?? "";
  const de0 = numericField(thermalEvent?.data, "de0_ue");
  const de45 = numericField(thermalEvent?.data, "de45_ue");
  const de90 = numericField(thermalEvent?.data, "de90_ue");
  const thermalShift =
    numericField(thermalEvent?.data, "mohr_center_shift_ue") ??
    (de0 !== null && de90 !== null
      ? 0.5 * (de0 + de90)
      : (de0 ?? de45 ?? de90));
  const thermalDriftAlert =
    thermalHoldDone &&
    ((thermalShift !== null && Math.abs(thermalShift) > 30) ||
      thermalText.includes("exceeding") ||
      thermalText.includes("hydrostatic thermal drift"));

  const rosetteEntry = latestActionEntry(
    run.log,
    "read_rosette_and_extensometer",
  );
  const rosetteEvent = rosetteEntry?.events.find((e) => e.kind === "readout");
  const rosetteText = rosetteEvent?.text ?? "";
  const e0 = numericField(rosetteEvent?.data, "e0_ue");
  const e90 = numericField(rosetteEvent?.data, "e90_ue");
  const epsAvg =
    numericField(rosetteEvent?.data, "eps_avg_ue") ??
    (e0 !== null && e90 !== null ? 0.5 * (e0 + e90) : null);
  const gammaXy = numericField(rosetteEvent?.data, "gamma_xy_ue");
  const mohrR = numericField(rosetteEvent?.data, "mohr_radius_ue");
  const eExt = numericField(rosetteEvent?.data, "e_ext_gpa");
  const eXh = numericField(rosetteEvent?.data, "e_xh_gpa");

  const unloadEntry = latestActionEntry(run.log, "unload_to_zero");
  const unloadEvent = unloadEntry?.events.find((e) => e.kind === "readout");
  const unloadText = unloadEvent?.text ?? "";
  const resRosette = numericField(unloadEvent?.data, "max_rosette_residual_ue");
  const resXhMm = numericField(unloadEvent?.data, "res_crosshead_mm");

  const loadOverCap = loadKn > loadCap;
  const shearAlert =
    rosetteRead &&
    ((gammaXy !== null && Math.abs(gammaXy) > 150) ||
      rosetteText.includes("swapped"));
  const slipAlert =
    (eXh !== null && eXh < 50) ||
    (resXhMm !== null && resXhMm > 0.1) ||
    unloadText.includes("wedge-grip slippage");
  const unloadOffsetAlert =
    unloadChecked &&
    !slipAlert &&
    ((resRosette !== null && resRosette > 30) ||
      unloadText.includes("plastic set"));

  const zeroThermalState: BadgeState =
    !bridgesZeroed && !thermalHoldDone
      ? "neutral"
      : thermalDriftAlert
        ? "alert"
        : "ok";
  const loadState: BadgeState = loadOverCap
    ? "alert"
    : loadKn > 0 && !bridgesZeroed
      ? "warn"
      : loadKn > 0 || unloadChecked
        ? "ok"
        : "neutral";
  const mohrState: BadgeState = !rosetteRead
    ? "neutral"
    : shearAlert
      ? "alert"
      : thermalDriftAlert
        ? "warn"
        : "ok";
  const modulusSlipState: BadgeState =
    !rosetteRead && !unloadChecked
      ? "neutral"
      : slipAlert || unloadOffsetAlert
        ? "alert"
        : "ok";

  const badges: StatusBadge[] = [
    {
      label:
        !bridgesZeroed && !thermalHoldDone
          ? "Zero / Thermal: pending"
          : thermalDriftAlert
            ? `Thermal drift: ${thermalShift !== null ? `${thermalShift >= 0 ? "+" : ""}${thermalShift.toFixed(0)} με` : "HIGH"} (DRIFT)`
            : thermalHoldDone
              ? `Zeroed · Thermal: ${thermalShift !== null ? `${thermalShift >= 0 ? "+" : ""}${thermalShift.toFixed(1)} με` : "stable"}`
              : "Bridges zeroed · Hold pending",
      state: zeroThermalState,
    },
    {
      label: loadOverCap
        ? `Load: ${loadKn.toFixed(2)} kN (OVER ${loadCap} CAP)`
        : loadKn > 0
          ? `Load: ${loadKn.toFixed(2)} kN${!bridgesZeroed ? " (unzeroed)" : " (elastic)"}`
          : unloadChecked
            ? "Load: 0.00 kN (unloaded)"
            : "Load: 0.00 kN (standby)",
      state: loadState,
    },
    {
      label: !rosetteRead
        ? "Rosette / Mohr: not read"
        : shearAlert
          ? `Mohr γxy: ${gammaXy !== null ? `${gammaXy >= 0 ? "+" : ""}${gammaXy.toFixed(0)} με` : "HIGH"} (SWAP)`
          : epsAvg !== null && gammaXy !== null
            ? `Mohr: εavg ${epsAvg.toFixed(0)}, γxy ${gammaXy.toFixed(0)} με`
            : "Rosette / Mohr: read",
      state: mohrState,
    },
    {
      label:
        !rosetteRead && !unloadChecked
          ? "Modulus / Slip: not checked"
          : slipAlert
            ? resXhMm !== null && resXhMm > 0.1
              ? `Grip slip: ${resXhMm.toFixed(2)} mm${eXh !== null ? ` · Exh ${eXh.toFixed(0)} GPa` : ""}`
              : `Moduli: Eext ${eExt?.toFixed(0) ?? "—"} / Exh ${eXh?.toFixed(0) ?? "—"} GPa (SLIP)`
            : unloadOffsetAlert
              ? `Unload residual: ${resRosette !== null ? `${resRosette.toFixed(0)} με` : "HIGH"}`
              : unloadChecked && resXhMm !== null
                ? `Unload: ${resXhMm.toFixed(3)} mm (elastic)`
                : eExt !== null && eXh !== null
                  ? `Moduli: Eext ${eExt.toFixed(1)} / Exh ${eXh.toFixed(1)} GPa`
                  : "Modulus / Slip: nominal",
      state: modulusSlipState,
    },
  ];

  // Mohr circle plot geometry: x=384..612 (w=228), y=46..162 (h=116), origin (454, 104)
  const originX = 454;
  const axisY = 104;
  const effAvg = epsAvg ?? 480;
  const effR = mohrR ?? 900;
  const effGamma = gammaXy ?? 0;
  const scale = Math.min(0.036, 42 / Math.max(effR, 200));
  const rawCx = originX + effAvg * scale;
  const circleCx = Math.max(428, Math.min(560, rawCx));
  const circleR = Math.max(14, Math.min(42, effR * scale));
  const theta =
    e0 !== null && e90 !== null
      ? Math.atan2(effGamma, e0 - e90)
      : shearAlert
        ? -1.15
        : 0;
  const pt0x = circleCx + circleR * Math.cos(theta);
  const pt0y = axisY - circleR * Math.sin(theta);
  const pt90x = circleCx - circleR * Math.cos(theta);
  const pt90y = axisY + circleR * Math.sin(theta);

  // Slip bar width (normalized so nominal E_xh/E_ext ~1.0 or slip <0.05 stays green, slip fills alert bar)
  const slipBarFillW = slipAlert
    ? resXhMm !== null
      ? Math.min(136, Math.max(58, (resXhMm / 0.6) * 136))
      : 108
    : unloadChecked || rosetteRead
      ? 14
      : 0;

  const svg = (
    <>
      {/* Top-left: Horizontal Dogbone Specimen & 0°/45°/90° Rosette */}
      <rect
        x="16"
        y="18"
        width="344"
        height="108"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          loadOverCap ? "alert" : shearAlert ? "alert" : loadState,
        )}
        strokeWidth="1.5"
      />
      <text
        x="188"
        y="35"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        6061-T6 Dogbone & 0°/45°/90° Rosette
      </text>

      {/* Opposing tensile load arrows */}
      <line
        x1="48"
        y1="74"
        x2="25"
        y2="74"
        stroke={adaptiveThemeStroke(loadState)}
        strokeWidth={loadKn > 0 ? "2.6" : "1.6"}
        strokeDasharray={loadKn > 0 ? undefined : "3 3"}
      />
      <polygon
        points="30,70 22,74 30,78"
        fill={adaptiveThemeStroke(loadState)}
      />
      <line
        x1="328"
        y1="74"
        x2="351"
        y2="74"
        stroke={adaptiveThemeStroke(loadState)}
        strokeWidth={loadKn > 0 ? "2.6" : "1.6"}
        strokeDasharray={loadKn > 0 ? undefined : "3 3"}
      />
      <polygon
        points="346,70 354,74 346,78"
        fill={adaptiveThemeStroke(loadState)}
      />

      {/* Left & right wedge grips */}
      <rect
        x="48"
        y="53"
        width="32"
        height="42"
        rx="4"
        fill={slipAlert ? "var(--alert-bg)" : "var(--wash)"}
        stroke={slipAlert ? "var(--legend-secondary)" : "var(--graph-axis)"}
        strokeWidth="1.6"
      />
      <rect
        x="296"
        y="53"
        width="32"
        height="42"
        rx="4"
        fill={slipAlert ? "var(--alert-bg)" : "var(--wash)"}
        stroke={slipAlert ? "var(--legend-secondary)" : "var(--graph-axis)"}
        strokeWidth="1.6"
      />

      {/* Dogbone coupon profile */}
      <path
        d="M80,58 L112,58 Q122,58 126,64 L250,64 Q254,58 264,58 L296,58 L296,90 L264,90 Q254,90 250,84 L126,84 Q122,90 112,90 L80,90 Z"
        fill={loadOverCap ? "var(--alert-bg)" : "var(--wash)"}
        stroke={loadOverCap ? "var(--legend-secondary)" : "var(--graph-axis)"}
        strokeWidth="1.6"
      />

      {/* 0° / 45° / 90° Rosette gauge overlay at (188, 74) */}
      <circle cx="188" cy="74" r="3" fill="var(--graph-axis)" />
      <line
        x1="188"
        y1="74"
        x2="220"
        y2="74"
        stroke="var(--pine)"
        strokeWidth="2.4"
      />
      <line
        x1="188"
        y1="74"
        x2="210"
        y2="52"
        stroke={
          shearAlert ? "var(--legend-secondary)" : "var(--legend-tertiary)"
        }
        strokeWidth="2.4"
      />
      <line
        x1="188"
        y1="74"
        x2="188"
        y2="46"
        stroke={shearAlert ? "var(--legend-secondary)" : "var(--pine)"}
        strokeWidth="2.4"
      />
      <text x="224" y="77" fontSize="8.5" fontWeight="700" fill="var(--ok-ink)">
        0°
      </text>
      <text
        x="213"
        y="53"
        fontSize="8.5"
        fontWeight="700"
        fill={shearAlert ? "var(--alert-ink)" : "var(--avail-ink)"}
      >
        45°
      </text>
      <text
        x="178"
        y="50"
        fontSize="8.5"
        fontWeight="700"
        fill={shearAlert ? "var(--alert-ink)" : "var(--ok-ink)"}
      >
        90°
      </text>

      <text
        x="188"
        y="116"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill={themeInk(loadState)}
      >
        F = {loadKn.toFixed(2)} kN (elastic cap ≤ {loadCap} kN)
      </text>

      {/* Bottom-left: Thermal Hold Shift Indicator */}
      <rect
        x="16"
        y="134"
        width="166"
        height="68"
        rx="8"
        fill={themeFill(zeroThermalState)}
        stroke={adaptiveThemeStroke(zeroThermalState)}
        strokeWidth="1.5"
      />
      <text
        x="99"
        y="151"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Zero-Load Thermal Hold
      </text>
      <rect
        x="28"
        y="159"
        width="142"
        height="12"
        rx="3"
        fill="var(--paper)"
        stroke="var(--graph-border)"
      />
      <line
        x1="60"
        y1="157"
        x2="60"
        y2="173"
        stroke="var(--pine)"
        strokeWidth="1.5"
      />
      {thermalHoldDone && (
        <rect
          x="60"
          y="161"
          width={
            thermalDriftAlert
              ? Math.min(
                  108,
                  Math.max(44, Math.abs(thermalShift ?? 150) * 0.55),
                )
              : 6
          }
          height="8"
          rx="2"
          fill={thermalDriftAlert ? "var(--legend-secondary)" : "var(--pine)"}
        />
      )}
      <text
        x="99"
        y="191"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(zeroThermalState)}
      >
        {thermalHoldDone
          ? thermalShift !== null
            ? `Δε = ${thermalShift >= 0 ? "+" : ""}${thermalShift.toFixed(1)} με${thermalDriftAlert ? " DRIFT!" : " OK"}`
            : "Completed"
          : bridgesZeroed
            ? "Bridges zeroed · Hold pending"
            : "Not zeroed / not run"}
      </text>

      {/* Bottom-middle: Crosshead Slip & Moduli Bar */}
      <rect
        x="192"
        y="134"
        width="168"
        height="68"
        rx="8"
        fill={themeFill(modulusSlipState)}
        stroke={adaptiveThemeStroke(modulusSlipState)}
        strokeWidth="1.5"
      />
      <text
        x="276"
        y="151"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Moduli & Crosshead Slip
      </text>
      <rect
        x="206"
        y="159"
        width="140"
        height="12"
        rx="3"
        fill="var(--paper)"
        stroke="var(--graph-border)"
      />
      {slipBarFillW > 0 && (
        <rect
          x="208"
          y="161"
          width={slipBarFillW}
          height="8"
          rx="2"
          fill={slipAlert ? "var(--legend-secondary)" : "var(--pine)"}
        />
      )}
      <text
        x="276"
        y="191"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(modulusSlipState)}
      >
        {slipAlert
          ? resXhMm !== null && resXhMm > 0.1
            ? `Slip ${resXhMm.toFixed(2)} mm · Exh ${eXh?.toFixed(0) ?? "—"} GPa`
            : `Exh ${eXh?.toFixed(1) ?? "—"} GPa (< 50 GPa)`
          : unloadChecked && resXhMm !== null
            ? `Residual ${resXhMm.toFixed(3)} mm OK`
            : eExt !== null && eXh !== null
              ? `Eext ${eExt.toFixed(0)} / Exh ${eXh.toFixed(0)} GPa`
              : "Not measured"}
      </text>

      {/* Right: Live Mohr's Strain Circle */}
      <rect
        x="372"
        y="18"
        width="252"
        height="184"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(mohrState)}
        strokeWidth="1.6"
      />
      <text
        x="498"
        y="37"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Mohr&apos;s Strain Circle (με)
      </text>
      <rect
        x="384"
        y="46"
        width="228"
        height="116"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      {/* ε and γ/2 axes */}
      <line
        x1="388"
        y1={axisY}
        x2="608"
        y2={axisY}
        stroke="var(--graph-border)"
        strokeWidth="1.2"
      />
      <line
        x1={originX}
        y1="50"
        x2={originX}
        y2="158"
        stroke="var(--graph-border)"
        strokeWidth="1.2"
        strokeDasharray="3 3"
      />
      <text x="604" y="100" textAnchor="end" fontSize="8.5" fill="var(--muted)">
        +ε
      </text>
      <text x={originX + 4} y="58" fontSize="8.5" fill="var(--muted)">
        γ/2
      </text>

      {rosetteRead ? (
        <>
          {thermalDriftAlert && (
            <>
              <circle
                cx={Math.max(418, circleCx - 22)}
                cy={axisY}
                r={circleR}
                fill="none"
                stroke="var(--graph-border)"
                strokeWidth="1.2"
                strokeDasharray="4 3"
              />
              <line
                x1={Math.max(418, circleCx - 22)}
                y1={axisY - 12}
                x2={circleCx - 3}
                y2={axisY - 12}
                stroke="var(--warn-ink)"
                strokeWidth="1.6"
              />
            </>
          )}
          <circle
            cx={circleCx}
            cy={axisY}
            r={circleR}
            fill={themeFill(mohrState)}
            fillOpacity="0.55"
            stroke={adaptiveThemeStroke(mohrState)}
            strokeWidth="2"
          />
          <line
            x1={pt90x}
            y1={pt90y}
            x2={pt0x}
            y2={pt0y}
            stroke={shearAlert ? "var(--legend-secondary)" : "var(--pine)"}
            strokeWidth="1.8"
          />
          <circle cx={circleCx} cy={axisY} r="2.8" fill="var(--graph-axis)" />
          <circle
            cx={pt0x}
            cy={pt0y}
            r="3.2"
            fill={shearAlert ? "var(--legend-secondary)" : "var(--pine)"}
          />
          <circle
            cx={pt90x}
            cy={pt90y}
            r="3.2"
            fill={shearAlert ? "var(--legend-secondary)" : "var(--pine)"}
          />
          {shearAlert && (
            <text
              x="546"
              y="62"
              textAnchor="middle"
              fontSize="9"
              fontWeight="700"
              fill="var(--alert-ink)"
            >
              Spurious γxy!
            </text>
          )}
          {thermalDriftAlert && !shearAlert && (
            <text
              x="544"
              y="62"
              textAnchor="middle"
              fontSize="9"
              fontWeight="700"
              fill="var(--warn-ink)"
            >
              Center shifted
            </text>
          )}
        </>
      ) : thermalDriftAlert ? (
        <>
          <circle cx={originX} cy={axisY} r="3" fill="var(--graph-border)" />
          <line
            x1={originX + 4}
            y1={axisY}
            x2={originX + 46}
            y2={axisY}
            stroke="var(--legend-secondary)"
            strokeWidth="2"
          />
          <circle
            cx={originX + 48}
            cy={axisY}
            r="4"
            fill="var(--legend-secondary)"
          />
          <text
            x="504"
            y="84"
            textAnchor="middle"
            fontSize="9.5"
            fontWeight="700"
            fill="var(--alert-ink)"
          >
            Hydrostatic shift (+{thermalShift?.toFixed(0) ?? "160"} με)
          </text>
        </>
      ) : (
        <>
          <circle
            cx="496"
            cy={axisY}
            r="28"
            fill="none"
            stroke="var(--graph-border)"
            strokeDasharray="4 4"
          />
          <text
            x="498"
            y="108"
            textAnchor="middle"
            fontSize="9.5"
            fill="var(--muted)"
          >
            Read rosette under load
          </text>
        </>
      )}

      <text
        x="498"
        y="179"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(mohrState)}
      >
        {rosetteRead
          ? `εavg ${epsAvg !== null ? epsAvg.toFixed(0) : "—"} · R ${mohrR !== null ? mohrR.toFixed(0) : "—"} · γxy ${gammaXy !== null ? gammaXy.toFixed(0) : "—"} με`
          : "Mohr invariants awaiting readout"}
      </text>
      <text
        x="498"
        y="193"
        textAnchor="middle"
        fontSize="9"
        fill="var(--muted)"
      >
        Uniaxial nominal: γxy ≈ 0 με, −ε90/ε0 ≈ 0.33
      </text>
    </>
  );

  return {
    heading:
      "Synthetic tensile dogbone, 0°/45°/90° rosette & Mohr circle schematic",
    caption:
      "Reflects bridge zeroing, zero-load thermal hold shift, applied uniaxial load, Mohr's strain circle invariants, and extensometer vs. crosshead slip.",
    badges,
    svg,
  };
}

/* 4. Thermal-Hydraulics Test Loop & DNB Margin Triage ----------------------- */

export function buildThermalHydraulicsView(run: BenchRun): SchematicView {
  const loop = panelMap(run, "Synthetic thermal-hydraulics loop");
  const flowVerified =
    loop.get("Pre-heat flow & pressure check") === "verified";
  const powerRaw =
    loop.get("Electric test heater power") ?? "0 kW (safe test cap ≤ 260 kW)";
  const powerKw = parseFirstNumber(powerRaw) ?? 0;
  const powerCapMatch = powerRaw.match(/≤\s*(\d+(?:\.\d+)?)/);
  const powerCap = powerCapMatch ? Number(powerCapMatch[1]) : 260;
  const ebLogged = loop.get("Primary energy balance logged") === "yes";
  const hxChecked = loop.get("Secondary HX transfer checked") === "yes";
  const dnbrRow = loop.get("Minimum DNBR evaluated") ?? "no";
  const dnbrEvaluated = dnbrRow.startsWith("yes");
  const standbyRow =
    loop.get("Heater standby / cutback") ?? "heater OFF (0 kW)";

  const preEntry = latestActionEntry(run.log, "verify_pressure_and_pump_flow");
  const preEvent = preEntry?.events.find((e) => e.kind === "readout");
  const ebEntry = latestActionEntry(run.log, "log_primary_energy_balance");
  const ebEvent = ebEntry?.events.find((e) => e.kind === "readout");
  const hxEntry = latestActionEntry(run.log, "inspect_secondary_hx_transfer");
  const hxEvent = hxEntry?.events.find((e) => e.kind === "readout");
  const dnbrEntry = latestActionEntry(run.log, "evaluate_dnbr_margin");
  const dnbrEvent = dnbrEntry?.events.find((e) => e.kind === "readout");

  const pressureMpa =
    numericField(ebEvent?.data, "pressure_mpa") ??
    numericField(preEvent?.data, "pressure_mpa");
  const massFlow =
    numericField(ebEvent?.data, "mass_flow_kg_s") ??
    numericField(preEvent?.data, "mass_flow_kg_s");
  const tInC = numericField(ebEvent?.data, "t_in_c");
  const tOutC = numericField(ebEvent?.data, "t_out_c");
  const subcoolingC = numericField(ebEvent?.data, "subcooling_c");

  const uaRatio = numericField(hxEvent?.data, "ua_ratio");
  const dtLmC = numericField(hxEvent?.data, "dt_lm_c");

  const dnbrVal =
    numericField(dnbrEvent?.data, "dnbr") ??
    (dnbrEvaluated ? parseFirstNumber(dnbrRow) : null);
  const qLocal = numericField(dnbrEvent?.data, "q_local_mw_m2");
  const qChf = numericField(dnbrEvent?.data, "q_chf_mw_m2");

  const heatedUnverified = run.log.some((entry) =>
    entry.events.some(
      (ev) =>
        ev.kind === "consequence" &&
        ev.text.includes("before verifying primary pressure"),
    ),
  );
  const powerOverCap = powerKw > powerCap;
  const inStandby = standbyRow.includes("in standby");

  const pumpLow = massFlow !== null && massFlow < 1.6;
  const pressLow = pressureMpa !== null && pressureMpa < 14.0;
  const subcoolLow = subcoolingC !== null && subcoolingC < 18.0;
  const hxFouled =
    (uaRatio !== null && uaRatio < 0.8) ||
    (hxEvent?.text.includes("FOULING") ?? false);

  const pumpPressState: BadgeState =
    !flowVerified && !ebLogged
      ? "neutral"
      : pumpLow || pressLow
        ? "alert"
        : "ok";
  const pressState: BadgeState =
    !flowVerified && !ebLogged ? "neutral" : pressLow ? "alert" : "ok";
  const pumpState: BadgeState =
    !flowVerified && !ebLogged ? "neutral" : pumpLow ? "alert" : "ok";
  const heaterState: BadgeState =
    powerOverCap || (heatedUnverified && powerKw > 0)
      ? "alert"
      : powerKw > 0
        ? "ok"
        : "neutral";
  const hxState: BadgeState = !hxChecked
    ? "neutral"
    : hxFouled
      ? "alert"
      : "ok";
  const subcoolHxState: BadgeState =
    !ebLogged && !hxChecked
      ? "neutral"
      : subcoolLow || hxFouled
        ? "alert"
        : "ok";
  const dnbrState: BadgeState =
    !dnbrEvaluated || dnbrVal === null
      ? "neutral"
      : dnbrVal < 1.3
        ? "alert"
        : "ok";

  const badges: StatusBadge[] = [
    {
      label:
        !flowVerified && !ebLogged
          ? "Pump / Pressure: not checked"
          : `Loop: ${pressureMpa !== null ? `${pressureMpa.toFixed(2)} MPa` : "checked"}${massFlow !== null ? ` · ${massFlow.toFixed(2)} kg/s` : ""}${pumpLow ? " (LOW FLOW)" : pressLow ? " (LOW P)" : ""}`,
      state: pumpPressState,
    },
    {
      label: powerOverCap
        ? `Heater: ${powerKw} kW (OVER ${powerCap} CAP)`
        : heatedUnverified && powerKw > 0
          ? `Heater: ${powerKw} kW (UNVERIFIED FLOW)`
          : inStandby
            ? `Heater: ${powerKw} kW (standby)`
            : powerKw > 0
              ? `Heater: ${powerKw} kW (active)`
              : "Heater: 0 kW (OFF)",
      state: heaterState,
    },
    {
      label:
        !ebLogged && !hxChecked
          ? "Subcooling / HX: not checked"
          : subcoolingC !== null && uaRatio !== null
            ? `Subcool ${subcoolingC.toFixed(1)} °C · HX UA ${uaRatio.toFixed(2)}${hxFouled ? " (FOULED)" : subcoolLow ? " (LOW)" : ""}`
            : uaRatio !== null
              ? `HX UA/UAnom: ${uaRatio.toFixed(2)}${hxFouled ? " (FOULED)" : " (clean)"}`
              : subcoolingC !== null
                ? `Subcooling: ${subcoolingC.toFixed(1)} °C${subcoolLow ? " (LOW)" : ""}`
                : "Subcooling / HX: checked",
      state: subcoolHxState,
    },
    {
      label:
        !dnbrEvaluated || dnbrVal === null
          ? "Min DNBR: not evaluated"
          : dnbrVal < 1.3
            ? `Min DNBR: ${dnbrVal.toFixed(2)} (< 1.30 ALERT)`
            : `Min DNBR: ${dnbrVal.toFixed(2)} (≥ 1.30 OK)`,
      state: dnbrState,
    },
  ];

  // DNBR vertical gauge: y=50..174 (height=124 px for 0.0..3.0 DNBR), 1.30 threshold at y=120.3
  const gaugeTop = 50;
  const gaugeH = 124;
  const gaugeBottom = gaugeTop + gaugeH;
  const thresholdY = gaugeBottom - (1.3 / 3.0) * gaugeH;
  const dnbrBarH =
    dnbrEvaluated && dnbrVal !== null
      ? (Math.max(0, Math.min(3.0, dnbrVal)) / 3.0) * gaugeH
      : 0;

  const svg = (
    <>
      {/* Left/Center: Closed-Loop Thermal-Hydraulics P&ID */}
      <rect
        x="16"
        y="18"
        width="416"
        height="184"
        rx="8"
        fill="var(--paper)"
        stroke="var(--graph-border)"
      />
      {/* Primary hot leg (top) and cold leg (bottom) piping */}
      <polyline
        points="82,88 82,76 356,76 356,84"
        fill="none"
        stroke={powerKw > 0 ? "var(--legend-secondary)" : "var(--graph-axis)"}
        strokeWidth="3"
      />
      <polyline
        points="356,156 356,166 82,166 82,152"
        fill="none"
        stroke="var(--legend-tertiary)"
        strokeWidth="3"
      />
      {/* Flow direction arrowheads on hot & cold legs */}
      <polygon
        points="272,72 280,76 272,80"
        fill={powerKw > 0 ? "var(--legend-secondary)" : "var(--graph-axis)"}
      />
      <polygon points="142,162 134,166 142,170" fill="var(--legend-tertiary)" />

      {/* Pressurizer connected via surge line */}
      <line
        x1="216"
        y1="62"
        x2="216"
        y2="76"
        stroke={adaptiveThemeStroke(pressState)}
        strokeWidth="2.4"
      />
      <rect
        x="162"
        y="25"
        width="108"
        height="37"
        rx="8"
        fill={themeFill(pressState)}
        stroke={adaptiveThemeStroke(pressState)}
        strokeWidth="1.6"
      />
      <text
        x="216"
        y="40"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Pressurizer
      </text>
      <text
        x="216"
        y="54"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(pressState)}
      >
        {pressureMpa !== null
          ? `${pressureMpa.toFixed(2)} MPa${pressLow ? " LOW!" : ""}`
          : "Unchecked"}
      </text>

      {/* Electrically Heated Test Section */}
      <rect
        x="28"
        y="88"
        width="108"
        height="64"
        rx="6"
        fill={themeFill(heaterState)}
        stroke={adaptiveThemeStroke(heaterState)}
        strokeWidth="1.8"
      />
      <text
        x="82"
        y="104"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Electric Heater
      </text>
      <polyline
        points="46,116 56,110 66,122 76,110 86,122 96,110 106,122 116,116"
        fill="none"
        stroke={powerKw > 0 ? "var(--legend-secondary)" : "var(--graph-border)"}
        strokeWidth="1.8"
      />
      <text
        x="82"
        y="137"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill={themeInk(heaterState)}
      >
        {powerKw} kW
      </text>
      <text
        x="82"
        y="148"
        textAnchor="middle"
        fontSize="8.5"
        fill="var(--muted)"
      >
        cap ≤ {powerCap} kW
      </text>

      {/* Secondary Heat Exchanger */}
      <rect
        x="298"
        y="84"
        width="120"
        height="72"
        rx="6"
        fill={themeFill(hxState)}
        stroke={adaptiveThemeStroke(hxState)}
        strokeWidth="1.8"
      />
      <text
        x="358"
        y="101"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Secondary HX
      </text>
      <polyline
        points="314,113 332,113 338,121 350,107 362,121 374,107 382,113 402,113"
        fill="none"
        stroke={hxFouled ? "var(--legend-secondary)" : "var(--legend-tertiary)"}
        strokeWidth="1.8"
        strokeDasharray={hxFouled ? "4 2" : undefined}
      />
      <text
        x="358"
        y="135"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill={themeInk(hxState)}
      >
        UA: {uaRatio !== null ? `${uaRatio.toFixed(2)}×` : "unchecked"}
      </text>
      <text
        x="358"
        y="149"
        textAnchor="middle"
        fontSize="9"
        fontWeight={hxFouled ? "700" : "400"}
        fill={hxFouled ? "var(--alert-ink)" : "var(--muted)"}
      >
        {hxFouled
          ? "FOULING ALERT!"
          : dtLmC !== null
            ? `ΔTlm ${dtLmC.toFixed(0)} °C`
            : "Clean / pending"}
      </text>

      {/* Circulating Pump on cold leg */}
      <circle
        cx="184"
        cy="166"
        r="16"
        fill={themeFill(pumpState)}
        stroke={adaptiveThemeStroke(pumpState)}
        strokeWidth="2"
      />
      <polygon
        points="178,160 192,166 178,172"
        fill={adaptiveThemeStroke(pumpState)}
      />
      <text
        x="208"
        y="162"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Circ. Pump
      </text>
      <text
        x="208"
        y="176"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(pumpState)}
      >
        {massFlow !== null
          ? `${massFlow.toFixed(2)} kg/s${pumpLow ? "!" : ""}`
          : "unchecked"}
      </text>

      {/* Center loop energy-balance telemetry */}
      <text
        x="216"
        y="108"
        textAnchor="middle"
        fontSize="10"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        {tInC !== null && tOutC !== null
          ? `T: ${tInC.toFixed(0)} → ${tOutC.toFixed(0)} °C`
          : "Primary ΔT: pending"}
      </text>
      <text
        x="216"
        y="125"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill={
          subcoolLow
            ? "var(--alert-ink)"
            : ebLogged
              ? "var(--ok-ink)"
              : "var(--muted)"
        }
      >
        Subcool:{" "}
        {subcoolingC !== null
          ? `${subcoolingC.toFixed(1)} °C${subcoolLow ? " LOW!" : ""}`
          : "—"}
      </text>

      {/* Right: Live DNBR Margin Bar Gauge */}
      <rect
        x="444"
        y="18"
        width="180"
        height="184"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(dnbrState)}
        strokeWidth="1.8"
      />
      <text
        x="534"
        y="37"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Min DNBR Margin
      </text>
      <rect
        x="462"
        y={gaugeTop}
        width="36"
        height={gaugeH}
        rx="4"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {/* Safe >= 1.30 band and alert < 1.30 band shading */}
      <rect
        x="463"
        y={gaugeTop + 1}
        width="34"
        height={thresholdY - gaugeTop - 1}
        fill="var(--ok-bg)"
        opacity="0.7"
      />
      <rect
        x="463"
        y={thresholdY}
        width="34"
        height={gaugeBottom - thresholdY - 1}
        fill="var(--alert-bg)"
        opacity="0.6"
      />
      {dnbrEvaluated && dnbrVal !== null && (
        <rect
          x="466"
          y={gaugeBottom - dnbrBarH}
          width="28"
          height={dnbrBarH}
          rx="2"
          fill={adaptiveThemeStroke(dnbrState)}
        />
      )}
      {/* 1.30 threshold line */}
      <line
        x1="457"
        y1={thresholdY}
        x2="504"
        y2={thresholdY}
        stroke="var(--legend-secondary)"
        strokeWidth="1.8"
        strokeDasharray="4 2"
      />
      <text x="506" y="58" fontSize="9" fill="var(--muted)">
        3.0
      </text>
      <text
        x="506"
        y={thresholdY + 3}
        fontSize="9"
        fontWeight="700"
        fill="var(--alert-ink)"
      >
        1.30 gate
      </text>
      <text x="506" y="174" fontSize="9" fill="var(--muted)">
        0.0
      </text>

      <text
        x="566"
        y="90"
        textAnchor="middle"
        fontSize="17"
        fontWeight="700"
        fill={themeInk(dnbrState)}
      >
        {dnbrEvaluated && dnbrVal !== null ? dnbrVal.toFixed(2) : "—"}
      </text>
      <text
        x="566"
        y="106"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(dnbrState)}
      >
        {dnbrEvaluated && dnbrVal !== null
          ? dnbrVal < 1.3
            ? "ALERT < 1.30"
            : "MARGIN OK"
          : "Pending"}
      </text>
      <text
        x="534"
        y="191"
        textAnchor="middle"
        fontSize="9"
        fill="var(--muted)"
      >
        {qLocal !== null && qChf !== null
          ? `q'' ${qLocal.toFixed(2)} / ${qChf.toFixed(2)} MW/m²`
          : "Evaluate DNBR under load"}
      </text>
    </>
  );

  return {
    heading: "Synthetic thermal-hydraulics test loop & DNBR margin schematic",
    caption:
      "Displays pressurized loop pump flow, pressurizer pressure, electric test heater load, secondary HX fouling ratio, and minimum DNBR against 1.30.",
    badges,
    svg,
  };
}

/* 5. Embedded PID Control Loop & ADC Aliasing Triage ------------------------ */

export function buildEmbeddedPidView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic embedded PID & ADC bench");
  const clampRaw =
    bench.get("PWM torque clamp") ??
    "100% (factory default — set ≤ 35% before drive)";
  const clampPct = parseFirstNumber(clampRaw) ?? 100;
  const clampDefault = clampRaw.includes("factory default");
  const clampOver = !clampDefault && clampPct > 35;

  const motorRaw = bench.get("Motor stage output") ?? "DISABLED (0% duty)";
  const runawayLatched = motorRaw.includes("RUNAWAY GUARD LATCHED");
  const motorEnabled = motorRaw.startsWith("ENABLED") || runawayLatched;

  const openLoopRaw = bench.get("Open-loop sign check") ?? "not run";
  const openLoopChecked = openLoopRaw !== "not run";
  const adcRaw = bench.get("ADC noise spectrum (fs=1 kHz)") ?? "not measured";
  const adcMeasured = adcRaw !== "not measured";
  const stepRaw = bench.get("Closed-loop step test") ?? "not run";
  const stepTested = stepRaw !== "not run";
  const inspectRaw =
    bench.get("Firmware & filter inspection") ?? "not inspected";
  const hardwareInspected = inspectRaw !== "not inspected";

  const openEntry = latestActionEntry(run.log, "run_open_loop_sign_check");
  const openEvent = openEntry?.events.find((e) => e.kind === "readout");
  const openDelta =
    numericField(openEvent?.data, "encoder_delta_counts") ??
    (openLoopChecked ? parseFirstNumber(openLoopRaw) : null);
  const openInverted =
    openLoopChecked &&
    (stringField(openEvent?.data, "polarity") === "inverted" ||
      openLoopRaw.includes("INVERTED") ||
      (openDelta !== null && openDelta < 0));

  const adcEntry = latestActionEntry(run.log, "measure_adc_noise_spectrum");
  const adcEvent = adcEntry?.events.find((e) => e.kind === "readout");
  const adcRms =
    numericField(adcEvent?.data, "rms_mv") ??
    (adcMeasured ? parseFirstNumber(adcRaw) : null);
  const peakMatch = adcRaw.match(/peak\s+(\d+(?:\.\d+)?)\s*Hz/i);
  const adcPeakHz =
    numericField(adcEvent?.data, "dominant_peak_hz") ??
    (peakMatch ? Number(peakMatch[1]) : null);
  const adcAliased =
    adcMeasured &&
    (booleanField(adcEvent?.data, "aliased") === true ||
      adcRaw.includes("ALIASED") ||
      (adcRms !== null && adcRms >= 1.2));

  const stepEntry = latestActionEntry(run.log, "run_closed_loop_step");
  const stepEvent = stepEntry?.events.find(
    (e) => e.kind === "readout" || e.kind === "consequence",
  );
  const stepBehavior = stringField(stepEvent?.data, "behavior") ?? "";
  const overshootMatch = stepRaw.match(
    /(?:measured|overshoot)\s+(\d+(?:\.\d+)?)%/i,
  );
  const settleMatch = stepRaw.match(/settle\s+(\d+(?:\.\d+)?)\s*s/i);
  const satMatch = stepRaw.match(/sat\s+(\d+(?:\.\d+)?)\s*ms/i);
  const stepOvershoot =
    numericField(stepEvent?.data, "overshoot_pct") ??
    (overshootMatch ? Number(overshootMatch[1]) : null);
  const stepSettling =
    numericField(stepEvent?.data, "settling_s") ??
    (settleMatch ? Number(settleMatch[1]) : null);
  const stepSatMs =
    numericField(stepEvent?.data, "saturation_ms") ??
    (satMatch ? Number(satMatch[1]) : null);
  const runawayTripped =
    booleanField(stepEvent?.data, "runaway_guard_tripped") === true ||
    runawayLatched ||
    stepRaw.includes("RUNAWAY") ||
    stepBehavior.includes("runaway");

  const inspectEntry = latestActionEntry(
    run.log,
    "inspect_anti_windup_and_filter",
  );
  const inspectEvent = inspectEntry?.events.find((e) => e.kind === "readout");
  const awEnabled =
    booleanField(inspectEvent?.data, "anti_windup_enabled") ??
    (hardwareInspected ? inspectRaw.includes("anti-windup ENABLED") : null);
  const rcInstalled =
    booleanField(inspectEvent?.data, "rc_filter_installed") ??
    (hardwareInspected ? inspectRaw.includes("RC filter INSTALLED") : null);
  const encSwapped =
    booleanField(inspectEvent?.data, "encoder_inverted") ??
    (hardwareInspected ? inspectRaw.includes("encoder SWAPPED") : null);

  let stepKind: "standby" | "clean" | "chatter" | "runaway" | "windup" =
    "standby";
  let stepLabel = "Run step test to plot";
  const stepPOnly =
    stepTested &&
    (stepRaw.includes("P-only") || stepBehavior.includes("proportional-only"));
  if (stepTested || runawayTripped) {
    if (runawayTripped) {
      stepKind = "runaway";
      stepLabel = "RUNAWAY GUARD TRIPPED!";
    } else if (
      stepBehavior.includes("chatter") ||
      stepRaw.includes("chatter") ||
      stepRaw.includes("150 Hz") ||
      adcAliased
    ) {
      stepKind = "chatter";
      stepLabel = "150 Hz aliased chatter";
    } else if (
      stepBehavior.includes("windup") ||
      stepRaw.includes("windup") ||
      (stepOvershoot !== null && stepOvershoot >= 35)
    ) {
      stepKind = "windup";
      stepLabel = `Windup overshoot (${stepOvershoot !== null ? `${stepOvershoot.toFixed(0)}%` : "44%"})`;
    } else {
      stepKind = "clean";
      stepLabel = stepPOnly
        ? `P-only step (${stepOvershoot?.toFixed(1) ?? "7.0"}% OS)`
        : `Clean damped (${stepOvershoot?.toFixed(1) ?? "8.0"}% OS)`;
    }
  }

  const clampState: BadgeState = clampDefault
    ? "neutral"
    : clampOver
      ? "alert"
      : "ok";
  const signState: BadgeState = !openLoopChecked
    ? "neutral"
    : openInverted
      ? "alert"
      : "ok";
  const adcState: BadgeState = !adcMeasured
    ? hardwareInspected && rcInstalled === false
      ? "alert"
      : "neutral"
    : adcAliased
      ? "alert"
      : "ok";
  const pidState: BadgeState =
    stepKind === "windup" || (hardwareInspected && awEnabled === false)
      ? "alert"
      : stepKind === "clean"
        ? "ok"
        : "neutral";
  const motorState: BadgeState =
    runawayLatched || stepKind === "runaway"
      ? "alert"
      : stepKind === "chatter" || stepKind === "windup"
        ? "alert"
        : stepPOnly
          ? "warn"
          : stepKind === "clean"
            ? "ok"
            : motorEnabled
              ? "warn"
              : "neutral";

  const badges: StatusBadge[] = [
    {
      label: clampDefault
        ? `PWM clamp: ${clampPct}% (default)`
        : clampOver
          ? `PWM clamp: ${clampPct}% (OVER 35%)`
          : `PWM clamp: ${clampPct}% (safe ≤ 35%)`,
      state: clampState,
    },
    {
      label: !openLoopChecked
        ? "Open-loop sign: not run"
        : openInverted
          ? openDelta !== null
            ? `Open-loop: ${openDelta} cts (INVERTED)`
            : "Open-loop: INVERTED"
          : openDelta !== null
            ? `Open-loop: +${openDelta} cts (nominal)`
            : "Open-loop: nominal",
      state: signState,
    },
    {
      label: !adcMeasured
        ? "ADC spectrum: not measured"
        : adcAliased
          ? `ADC FFT: ${adcRms !== null ? `${adcRms.toFixed(1)} mVrms` : "ALIASED"} (${adcPeakHz !== null ? `${adcPeakHz.toFixed(0)} Hz` : "150 Hz"} ALIAS)`
          : `ADC FFT: ${adcRms !== null ? `${adcRms.toFixed(2)} mVrms` : "clean"} (clean)`,
      state: !adcMeasured ? "neutral" : adcAliased ? "alert" : "ok",
    },
    {
      label:
        !stepTested && !runawayTripped && !motorEnabled
          ? "Step: not run · Motor OFF"
          : stepKind === "runaway"
            ? `Step: RUNAWAY · ${runawayLatched ? "LATCHED" : "Motor OFF"}`
            : stepKind === "chatter"
              ? `Step: 150 Hz chatter · ${motorEnabled ? "Motor ON" : "Motor OFF"}`
              : stepKind === "windup"
                ? `Step: ${stepOvershoot !== null ? `${stepOvershoot.toFixed(0)}%` : "44%"} windup · ${motorEnabled ? "Motor ON" : "Motor OFF"}`
                : stepKind === "clean"
                  ? `Step: ${stepOvershoot !== null ? `${stepOvershoot.toFixed(1)}%` : "8.0%"} damped · ${motorEnabled ? "Motor ON" : "Motor OFF"}`
                  : "Step: not run · Motor ENABLED",
      state: motorState,
    },
  ];

  // Step-response trace polyline: plot x=426..604 (w=178), baseline y=142, setpoint y=96 (step = 46 px)
  const tracePts: string[] = [];
  const tx0 = 426;
  const tw = 178;
  const baseY = 142;
  const spY = 96;
  for (let i = 0; i <= 80; i += 1) {
    const u = i / 80;
    const x = tx0 + u * tw;
    let y = baseY;
    if (stepKind === "clean") {
      const resp =
        1 -
        Math.exp(-7.2 * u) * (Math.cos(10.5 * u) + 0.62 * Math.sin(10.5 * u));
      y = baseY - 46 * Math.max(0, resp);
    } else if (stepKind === "chatter") {
      const resp =
        1 - Math.exp(-6.0 * u) * (Math.cos(9.0 * u) + 0.55 * Math.sin(9.0 * u));
      const chatter = u > 0.06 ? 10.5 * Math.sin(u * 38 * Math.PI) : 0;
      y = Math.max(54, Math.min(146, baseY - 46 * Math.max(0, resp) + chatter));
    } else if (stepKind === "runaway") {
      const surge = Math.min(1, u * 4.5);
      y = baseY - 84 * surge;
    } else if (stepKind === "windup") {
      // Huge ~44% windup overshoot peaking near u=0.35 and slow recovery
      const rise = 1 - Math.exp(-5.5 * u);
      const bulge = 0.54 * Math.exp(-0.5 * ((u - 0.34) / 0.16) ** 2);
      const resp = Math.max(0, rise + bulge - 0.14 * Math.exp(-3.5 * u));
      y = Math.max(56, baseY - 46 * resp);
    }
    tracePts.push(`${x.toFixed(1)},${y.toFixed(1)}`);
  }

  const svg = (
    <>
      {/* Left/Center: Embedded PID Feedback Block Diagram */}
      <rect
        x="16"
        y="18"
        width="368"
        height="184"
        rx="8"
        fill="var(--paper)"
        stroke="var(--graph-border)"
      />
      <text
        x="200"
        y="36"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        1 kHz Discrete Servo PID Feedback Loop
      </text>

      {/* Setpoint summing junction */}
      <text
        x="46"
        y="55"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill="var(--muted)"
      >
        Setpoint
      </text>
      <circle
        cx="46"
        cy="76"
        r="12"
        fill={openInverted ? "var(--alert-bg)" : "var(--wash)"}
        stroke={openInverted ? "var(--legend-secondary)" : "var(--graph-axis)"}
        strokeWidth="1.6"
      />
      <text
        x="46"
        y="80"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Σ
      </text>
      <text
        x="53"
        y="100"
        fontSize="10"
        fontWeight="700"
        fill={openInverted ? "var(--alert-ink)" : "var(--ok-ink)"}
      >
        {openInverted ? "+" : "−"}
      </text>

      {/* Forward path arrows */}
      <line
        x1="58"
        y1="76"
        x2="72"
        y2="76"
        stroke="var(--graph-axis)"
        strokeWidth="1.8"
      />
      <polygon points="69,73 75,76 69,79" fill="var(--graph-axis)" />

      {/* PID block */}
      <rect
        x="75"
        y="56"
        width="70"
        height="40"
        rx="5"
        fill={themeFill(pidState)}
        stroke={adaptiveThemeStroke(pidState)}
        strokeWidth="1.6"
      />
      <text
        x="110"
        y="73"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        PID
      </text>
      <text
        x="110"
        y="88"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill={themeInk(pidState)}
      >
        {hardwareInspected && awEnabled !== null
          ? awEnabled
            ? "AW: ON"
            : "AW: OFF!"
          : "Kp · Ki"}
      </text>

      <line
        x1="145"
        y1="76"
        x2="159"
        y2="76"
        stroke="var(--graph-axis)"
        strokeWidth="1.8"
      />
      <polygon points="156,73 162,76 156,79" fill="var(--graph-axis)" />

      {/* PWM Clamp block */}
      <rect
        x="162"
        y="56"
        width="88"
        height="40"
        rx="5"
        fill={themeFill(clampState)}
        stroke={adaptiveThemeStroke(clampState)}
        strokeWidth="1.6"
      />
      <text
        x="206"
        y="73"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        PWM Clamp
      </text>
      <text
        x="206"
        y="88"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(clampState)}
      >
        ≤ {clampPct}%{clampDefault ? " def" : ""}
      </text>

      <line
        x1="250"
        y1="76"
        x2="264"
        y2="76"
        stroke="var(--graph-axis)"
        strokeWidth="1.8"
      />
      <polygon points="261,73 267,76 261,79" fill="var(--graph-axis)" />

      {/* Motor Stage block */}
      <rect
        x="267"
        y="56"
        width="102"
        height="40"
        rx="5"
        fill={themeFill(motorState)}
        stroke={adaptiveThemeStroke(motorState)}
        strokeWidth="1.6"
      />
      <text
        x="318"
        y="73"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Motor Stage
      </text>
      <text
        x="318"
        y="88"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill={themeInk(motorState)}
      >
        {runawayLatched ? "LATCHED!" : motorEnabled ? "ENABLED" : "OFF (0%)"}
      </text>

      {/* Feedback path: Motor -> Encoder -> Anti-Aliasing ADC -> Summing junction */}
      <line
        x1="318"
        y1="96"
        x2="318"
        y2="127"
        stroke="var(--graph-axis)"
        strokeWidth="1.8"
      />
      <polygon points="315,124 318,130 321,124" fill="var(--graph-axis)" />

      {/* Encoder block */}
      <rect
        x="252"
        y="130"
        width="117"
        height="42"
        rx="5"
        fill={themeFill(signState)}
        stroke={adaptiveThemeStroke(signState)}
        strokeWidth="1.6"
      />
      <text
        x="310"
        y="147"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Quad Encoder
      </text>
      <text
        x="310"
        y="163"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill={themeInk(signState)}
      >
        {openLoopChecked
          ? openInverted
            ? `${openDelta ?? "-48"} INVERTED!`
            : `+${openDelta ?? 48} cts OK`
          : "Sign unchecked"}
      </text>

      <line
        x1="252"
        y1="151"
        x2="236"
        y2="151"
        stroke="var(--graph-axis)"
        strokeWidth="1.8"
      />
      <polygon points="239,148 233,151 239,154" fill="var(--graph-axis)" />

      {/* Anti-Aliasing RC Filter + ADC block */}
      <rect
        x="84"
        y="130"
        width="149"
        height="42"
        rx="5"
        fill={themeFill(adcState)}
        stroke={adaptiveThemeStroke(adcState)}
        strokeWidth="1.6"
      />
      <text
        x="158"
        y="147"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Anti-Aliasing ADC (1 kHz)
      </text>
      <text
        x="158"
        y="163"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill={themeInk(adcState)}
      >
        {adcMeasured
          ? adcAliased
            ? `${adcPeakHz?.toFixed(0) ?? "150"} Hz ALIAS!`
            : `${adcRms?.toFixed(2) ?? "0.85"} mVrms OK`
          : hardwareInspected && rcInstalled !== null
            ? rcInstalled
              ? "RC J4: INSTALLED"
              : "RC J4: BYPASSED!"
            : "FFT not measured"}
      </text>

      {/* Return line to summing junction */}
      <polyline
        points="84,151 46,151 46,91"
        fill="none"
        stroke={openInverted ? "var(--legend-secondary)" : "var(--graph-axis)"}
        strokeWidth="1.8"
      />
      <polygon
        points="43,94 46,88 49,94"
        fill={openInverted ? "var(--legend-secondary)" : "var(--graph-axis)"}
      />

      {/* Jumper inspection summary line */}
      <text
        x="200"
        y="191"
        textAnchor="middle"
        fontSize="9"
        fill="var(--muted)"
      >
        {hardwareInspected
          ? `Inspect: AW ${awEnabled ? "ON" : "OFF"} · RC ${rcInstalled ? "IN" : "BYPASS"} · Enc ${encSwapped ? "SWAPPED" : "OK"}`
          : "Firmware anti-windup & RC jumper J4 not inspected"}
      </text>

      {/* Right: Closed-Loop Step-Response Scope */}
      <rect
        x="396"
        y="18"
        width="228"
        height="184"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          stepKind === "clean"
            ? "ok"
            : stepKind === "standby"
              ? "neutral"
              : "alert",
        )}
        strokeWidth="1.8"
      />
      <text
        x="510"
        y="37"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Step-Response Trace
      </text>
      <rect
        x="408"
        y="46"
        width="204"
        height="106"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      {/* Clamp ceiling line, setpoint 1.0 line, baseline 0.0 line */}
      <line
        x1="424"
        y1="58"
        x2="606"
        y2="58"
        stroke={
          stepKind === "runaway"
            ? "var(--legend-secondary)"
            : "var(--graph-grid)"
        }
        strokeDasharray="3 3"
      />
      <line
        x1="424"
        y1={spY}
        x2="606"
        y2={spY}
        stroke="var(--pine)"
        strokeDasharray="4 3"
      />
      <line
        x1="424"
        y1={baseY}
        x2="606"
        y2={baseY}
        stroke="var(--graph-axis)"
      />
      <text x="411" y="99" fontSize="8" fill="var(--muted)">
        1.0
      </text>
      <text x="411" y="145" fontSize="8" fill="var(--muted)">
        0.0
      </text>
      <polyline
        points={tracePts.join(" ")}
        fill="none"
        stroke={
          stepKind === "clean"
            ? "var(--pine)"
            : stepKind === "standby"
              ? "var(--muted)"
              : "var(--legend-secondary)"
        }
        strokeWidth={stepKind === "standby" ? "1.4" : "2.2"}
        strokeDasharray={stepKind === "standby" ? "5 4" : undefined}
      />
      <text
        x="510"
        y="172"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill={
          stepKind === "clean"
            ? "var(--ok-ink)"
            : stepKind === "standby"
              ? "var(--graph-text)"
              : "var(--alert-ink)"
        }
      >
        {stepLabel}
      </text>
      <text
        x="510"
        y="189"
        textAnchor="middle"
        fontSize="9.5"
        fill="var(--muted)"
      >
        {stepSettling !== null
          ? `Settle ${stepSettling.toFixed(2)} s · Sat ${stepSatMs?.toFixed(0) ?? "0"} ms`
          : "fs = 1000 Hz · fN = 500 Hz"}
      </text>
    </>
  );

  return {
    heading: "Synthetic embedded PID control loop & step-response schematic",
    caption:
      "Mirrors PWM torque clamp, open-loop encoder polarity, idle 1 kHz ADC aliasing check, firmware jumper inspection, and closed-loop step trace.",
    badges,
    svg,
  };
}
