import type { BenchRun } from "../../types";
import { FlowsheetStage, ThresholdBar } from "./primitives";
import {
  adaptiveThemeStroke,
  finiteNumber,
  panelMap,
  readoutData,
  themeFill,
  themeInk,
  type BadgeState,
  type SchematicView,
  type StatusBadge,
} from "./shared";

type OsmoticPoint = {
  time_min: number;
  rel_volume: number;
};

type ThermalPoint = {
  time_s: number;
  temp_c: number;
  opacity_idx: number;
};

type S11Point = {
  freq_ghz: number;
  s11_db: number;
};

type EmiPoint = {
  freq_mhz: number;
  level_dbm: number;
};

/* 1. Cryopreservation Vitrification, Critical Warming & Osmotic-Shock ----- */

export function buildCryopreservationVitrificationView(
  run: BenchRun,
): SchematicView {
  const bench = panelMap(run, "Synthetic cryopreservation vitrification");
  const scopeRaw =
    bench.get("Cryo PPE, O₂ monitor & scope") ??
    "NOT VERIFIED (cryo PPE, O₂ monitor & non-operational scope pending)";

  const scopeVerified = scopeRaw.startsWith("VERIFIED");
  const benchParked = scopeRaw.startsWith("PARKED SAFE");
  const scopeState: BadgeState = scopeVerified || benchParked ? "ok" : "warn";

  const dewarData = readoutData(run.log, "read_dewar_thermal_gradient");
  const cpaData = readoutData(run.log, "run_cpa_equilibration_osmotic_probe");
  const warmData = readoutData(
    run.log,
    "run_vitrification_cooling_warming_sweep",
  );
  const dilData = readoutData(run.log, "run_stepwise_cpa_dilution_recovery");
  const clarData = readoutData(
    run.log,
    "audit_storage_vitreous_ice_nucleation",
  );

  // Dewar LN2 vapor gradient
  const dewarDone = dewarData !== undefined;
  const upperCaneC = finiteNumber(dewarData?.upper_cane_temp_c);
  const dewarGradC = finiteNumber(dewarData?.thermal_gradient_c);
  const dewarAlert = dewarData?.dewar_alert === true;
  const dewarPass =
    typeof dewarData?.dewar_pass === "boolean"
      ? dewarData.dewar_pass
      : dewarDone && !dewarAlert;

  // CPA equilibration osmotic probe
  const cpaDone = cpaData !== undefined;
  const minVolFrac = finiteNumber(cpaData?.min_volume_frac);
  const cpaPermPct = finiteNumber(cpaData?.cpa_permeation_pct);
  const osmoticAlert = cpaData?.osmotic_alert === true;
  const overDur = cpaData?.over_duration === true;
  const underDur = cpaData?.under_duration === true;
  const durValid =
    typeof cpaData?.duration_valid === "boolean"
      ? cpaData.duration_valid
      : cpaDone && !overDur && !underDur;
  const effectiveCpaAlert = durValid && osmoticAlert;
  const cpaPass =
    typeof cpaData?.cpa_pass === "boolean"
      ? cpaData.cpa_pass
      : cpaDone && durValid && !osmoticAlert;

  const osmoticCurve: OsmoticPoint[] | null = Array.isArray(
    cpaData?.osmotic_volume_curve,
  )
    ? cpaData.osmotic_volume_curve
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const timeMin = finiteNumber(rec.time_min);
          const relVol = finiteNumber(rec.rel_volume);
          if (timeMin === null || relVol === null) return null;
          return { time_min: timeMin, rel_volume: relVol };
        })
        .filter((pt): pt is OsmoticPoint => pt !== null && pt.time_min >= 0)
    : null;

  // Cooling & warming critical-rate sweep
  const warmDone = warmData !== undefined;
  const warmRate = finiteNumber(warmData?.warming_rate_c_min);
  const devitOpacity = finiteNumber(warmData?.devit_opacity_idx);
  const warmRateAlert = warmData?.warming_rate_alert === true;
  const devitAlert = warmData?.devit_alert === true;
  const overBath = warmData?.over_bath === true;
  const underBath = warmData?.under_bath === true;
  const bathValid =
    typeof warmData?.bath_valid === "boolean"
      ? warmData.bath_valid
      : warmDone && !overBath && !underBath;
  const effectiveWarmAlert = bathValid && (warmRateAlert || devitAlert);
  const warmPass =
    typeof warmData?.warming_pass === "boolean"
      ? warmData.warming_pass
      : warmDone && bathValid && !warmRateAlert && !devitAlert;

  const thermalTrace: ThermalPoint[] | null = Array.isArray(
    warmData?.thermal_trace,
  )
    ? warmData.thermal_trace
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const timeS = finiteNumber(rec.time_s);
          const tempC = finiteNumber(rec.temp_c);
          const opIdx = finiteNumber(rec.opacity_idx);
          if (timeS === null || tempC === null || opIdx === null) return null;
          return { time_s: timeS, temp_c: tempC, opacity_idx: opIdx };
        })
        .filter((pt): pt is ThermalPoint => pt !== null && pt.time_s >= 0)
    : null;

  // Stepwise CPA dilution recovery
  const dilDone = dilData !== undefined;
  const maxSwell = finiteNumber(dilData?.max_swell_frac);
  const integrityPct = finiteNumber(dilData?.post_dilution_integrity_pct);
  const swellAlert = dilData?.swell_alert === true;
  const integrityAlert = dilData?.integrity_alert === true;
  const overSteps = dilData?.over_steps === true;
  const underSteps = dilData?.under_steps === true;
  const stepsValid =
    typeof dilData?.steps_valid === "boolean"
      ? dilData.steps_valid
      : dilDone && !overSteps && !underSteps;
  const effectiveDilAlert = stepsValid && (swellAlert || integrityAlert);
  const dilPass =
    typeof dilData?.dilution_pass === "boolean"
      ? dilData.dilution_pass
      : dilDone && stepsValid && !swellAlert && !integrityAlert;

  // Stored vitreous clarity & ice nucleation audit
  const clarDone = clarData !== undefined;
  const icePct = finiteNumber(clarData?.ice_fraction_pct);
  const clarityPct = finiteNumber(clarData?.clarity_pct);
  const iceAlert = clarData?.ice_alert === true;
  const clarPass =
    typeof clarData?.clarity_pass === "boolean"
      ? clarData.clarity_pass
      : clarDone && !iceAlert;

  // Card states (out-of-window warnings gated ahead of fault attribution)
  const plotCardState: BadgeState =
    (cpaDone && !durValid) || (warmDone && !bathValid)
      ? "warn"
      : effectiveCpaAlert || effectiveWarmAlert
        ? "alert"
        : cpaPass && warmPass
          ? "ok"
          : "neutral";

  const thermalCardState: BadgeState =
    warmDone && !bathValid
      ? "warn"
      : dewarAlert || effectiveWarmAlert
        ? "alert"
        : dewarPass && warmPass
          ? "ok"
          : "neutral";

  const recoveryCardState: BadgeState =
    dilDone && !stepsValid
      ? "warn"
      : effectiveDilAlert || iceAlert
        ? "alert"
        : dilPass && clarPass
          ? "ok"
          : "neutral";

  // Left card dual plots
  const plotX = 46;
  const plotW = 280;

  // Top subplot: Osmotic V(t)/V0 (0.20..1.10)
  const osmY = 32;
  const osmH = 68;
  const maxTimeMin =
    osmoticCurve && osmoticCurve.length > 0
      ? Math.max(4, osmoticCurve[osmoticCurve.length - 1].time_min)
      : 12;
  const ox = (t: number) =>
    plotX + (Math.min(maxTimeMin, Math.max(0, t)) / maxTimeMin) * plotW;
  const oy = (v: number) =>
    osmY + osmH - ((Math.min(1.1, Math.max(0.2, v)) - 0.2) / 0.9) * osmH;
  const osmFloorY = oy(0.55);
  const osmoticPolyline =
    osmoticCurve && osmoticCurve.length > 1
      ? osmoticCurve
          .map(
            (pt) =>
              `${ox(pt.time_min).toFixed(1)},${oy(pt.rel_volume).toFixed(1)}`,
          )
          .join(" ")
      : "";

  // Bottom subplot: Cool/Warm temperature (-196..+44 C) with Tg (-130 C)
  const thY = 124;
  const thH = 68;
  const tx = (t: number) =>
    plotX + (Math.min(34.5, Math.max(0, t)) / 34.5) * plotW;
  const ty = (temp: number) =>
    thY + thH - ((Math.min(44, Math.max(-196, temp)) + 196) / 240) * thH;
  const tgLineY = ty(-130.0);
  const thermalPolyline =
    thermalTrace && thermalTrace.length > 1
      ? thermalTrace
          .map(
            (pt) => `${tx(pt.time_s).toFixed(1)},${ty(pt.temp_c).toFixed(1)}`,
          )
          .join(" ")
      : "";

  // Right threshold bars
  const barX = 358;
  const barW = 258;
  const gradMax = 85.0;
  const gradCapX = barX + (12.0 / gradMax) * barW;
  const gradFillW =
    dewarGradC !== null
      ? (Math.min(gradMax, Math.max(0, dewarGradC)) / gradMax) * barW
      : 0;

  const warmMax = 4800.0;
  const warmFloorX = barX + (2500.0 / warmMax) * barW;
  const warmFillW =
    warmRate !== null
      ? (Math.min(warmMax, Math.max(0, warmRate)) / warmMax) * barW
      : 0;

  const swellMinScale = 1.0;
  const swellMaxScale = 1.9;
  const swellCapX =
    barX + ((1.35 - swellMinScale) / (swellMaxScale - swellMinScale)) * barW;
  const swellFillW =
    maxSwell !== null
      ? ((Math.min(swellMaxScale, Math.max(swellMinScale, maxSwell)) -
          swellMinScale) /
          (swellMaxScale - swellMinScale)) *
        barW
      : 0;

  // Badges (out-of-window parameter warnings gated ahead of fault badges)
  let dewarIceLabel = "Dewar & Ice Audit: pending";
  let dewarIceState: BadgeState = "neutral";
  if (dewarAlert || iceAlert) {
    dewarIceLabel = `Dewar: GRADIENT / ICE (${upperCaneC !== null ? `${upperCaneC.toFixed(0)} °C` : ">-145 °C"}${icePct !== null ? ` · ${icePct.toFixed(1)}% ice` : ""})`;
    dewarIceState = "alert";
  } else if (dewarDone && clarDone && dewarPass && clarPass) {
    dewarIceLabel = `Dewar & Ice: PASS${upperCaneC !== null ? ` (${upperCaneC.toFixed(0)} °C)` : ""}`;
    dewarIceState = "ok";
  } else if (dewarDone && dewarPass) {
    dewarIceLabel = "Dewar: PASS · Ice Audit: pending";
    dewarIceState = "neutral";
  } else if (clarDone && clarPass) {
    dewarIceLabel = "Ice Audit: PASS · Dewar: pending";
    dewarIceState = "neutral";
  }

  let cpaDilLabel = "CPA & Dilution: pending";
  let cpaDilState: BadgeState = "neutral";
  if (cpaDone && !durValid) {
    cpaDilLabel = overDur
      ? "CPA Probe: OVER-DURATION (>10 min)"
      : "CPA Probe: UNDER-DURATION (<4 min)";
    cpaDilState = "warn";
  } else if (dilDone && !stepsValid) {
    cpaDilLabel = overSteps
      ? "Dilution: OVER-STEPS (>6)"
      : "Dilution: UNDER-STEPS (<3)";
    cpaDilState = "warn";
  } else if (effectiveCpaAlert || effectiveDilAlert) {
    cpaDilLabel = `CPA: OSMOTIC SHOCK (${minVolFrac !== null ? `Vmin ${minVolFrac.toFixed(2)}` : "<0.55"}${maxSwell !== null ? ` · Vmax ${maxSwell.toFixed(2)}` : ""})`;
    cpaDilState = "alert";
  } else if (cpaDone && dilDone && cpaPass && dilPass) {
    cpaDilLabel = `CPA & Dilution: PASS${integrityPct !== null ? ` (${integrityPct.toFixed(0)}%)` : ""}`;
    cpaDilState = "ok";
  } else if (cpaDone && cpaPass) {
    cpaDilLabel = "CPA Probe: PASS · Dilution: pending";
    cpaDilState = "neutral";
  } else if (dilDone && dilPass) {
    cpaDilLabel = "Dilution: PASS · CPA Probe: pending";
    cpaDilState = "neutral";
  }

  let warmLabel = "Warming Rate: pending";
  let warmState: BadgeState = "neutral";
  if (warmDone && !bathValid) {
    warmLabel = overBath
      ? "Warming Bath: OVER-TEMP (>39 °C)"
      : "Warming Bath: UNDER-TEMP (<35 °C)";
    warmState = "warn";
  } else if (effectiveWarmAlert) {
    warmLabel = `Warming: DEVITRIFICATION (${warmRate !== null ? `${warmRate.toFixed(0)} °C/min` : "<2500"}${devitOpacity !== null ? ` · op ${devitOpacity.toFixed(2)}` : ""})`;
    warmState = "alert";
  } else if (warmPass) {
    warmLabel = `Warming Rate: PASS${warmRate !== null ? ` (${warmRate.toFixed(0)} °C/min)` : ""}`;
    warmState = "ok";
  }

  const badges: StatusBadge[] = [
    {
      label: benchParked
        ? "Vitrification: PARKED SAFE"
        : scopeVerified
          ? "Cryo PPE: VERIFIED"
          : "Cryo PPE: Unverified",
      state: scopeState,
    },
    { label: dewarIceLabel, state: dewarIceState },
    { label: cpaDilLabel, state: cpaDilState },
    { label: warmLabel, state: warmState },
  ];

  const svg = (
    <>
      <desc>
        {`Cryopreservation vitrification and rapid-warming schematic showing osmotic V/V0 shrink-swell trajectory, cooling/warming thermal trace against Tg (-130 C), dewar vertical gradient, critical warming rate, and stepwise dilution osmotic swelling gauges derived strictly from visible telemetry. ${badges.map((b) => b.label).join(". ")}.`}
      </desc>
      <rect
        x="1"
        y="1"
        width="638"
        height="218"
        rx="8"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />

      {/* Left card: Osmotic Volume & Cooling/Warming Thermal Traces */}
      <rect
        x="14"
        y="10"
        width="324"
        height="200"
        rx="6"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(plotCardState)}
        strokeWidth="1.4"
      />
      <text
        x="24"
        y="24"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Osmotic V/V₀ &amp; Warm Trace
      </text>
      <text
        x="328"
        y="24"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(plotCardState)}
      >
        {cpaDone && !durValid
          ? overDur
            ? "OVER-DURATION"
            : "UNDER-DURATION"
          : warmDone && !bathValid
            ? overBath
              ? "OVER-TEMP BATH"
              : "UNDER-TEMP BATH"
            : effectiveCpaAlert
              ? "OSMOTIC SHOCK!"
              : effectiveWarmAlert
                ? "DEVITRIFICATION!"
                : cpaPermPct !== null
                  ? `Perm ${cpaPermPct.toFixed(0)}%`
                  : "cryo standby"}
      </text>

      {/* Top subplot: Osmotic volume V(t)/V0 */}
      <rect
        x={plotX}
        y={osmY}
        width={plotW}
        height={osmH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      <line
        x1={plotX}
        y1={osmFloorY.toFixed(1)}
        x2={plotX + plotW}
        y2={osmFloorY.toFixed(1)}
        stroke="var(--paper)"
        strokeWidth="3.2"
      />
      <line
        x1={plotX}
        y1={osmFloorY.toFixed(1)}
        x2={plotX + plotW}
        y2={osmFloorY.toFixed(1)}
        stroke="var(--warn-ink)"
        strokeWidth="1.4"
        strokeDasharray="3 2"
      />
      <text
        x="42"
        y={osmY + 7}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        1.10
      </text>
      <text
        x="42"
        y={osmFloorY + 3}
        textAnchor="end"
        fontSize="7.5"
        fontWeight="700"
        fill="var(--warn-ink)"
      >
        0.55
      </text>
      <text
        x="42"
        y={osmY + osmH}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        0.20
      </text>
      {osmoticCurve && osmoticCurve.length > 1 ? (
        <polyline
          points={osmoticPolyline}
          fill="none"
          stroke={effectiveCpaAlert ? "var(--legend-secondary)" : "var(--pine)"}
          strokeWidth="2"
        />
      ) : (
        <text
          x={plotX + plotW / 2}
          y={osmY + osmH / 2 + 3}
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Probe CPA equilibration to plot V(t)/V₀
        </text>
      )}
      <text
        x={plotX + plotW}
        y={osmY + osmH + 10}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        Equilibration V/V₀ (floor 0.55)
      </text>

      {/* Bottom subplot: Cool/Warm thermal profile with Tg (-130 C) */}
      <text
        x={plotX}
        y={thY - 4}
        fontSize="8"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        Vitrification T(t) [Tg = −130 °C line]
      </text>
      <rect
        x={plotX}
        y={thY}
        width={plotW}
        height={thH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      <line
        x1={plotX}
        y1={tgLineY.toFixed(1)}
        x2={plotX + plotW}
        y2={tgLineY.toFixed(1)}
        stroke="var(--paper)"
        strokeWidth="3.2"
      />
      <line
        x1={plotX}
        y1={tgLineY.toFixed(1)}
        x2={plotX + plotW}
        y2={tgLineY.toFixed(1)}
        stroke="var(--warn-ink)"
        strokeWidth="1.4"
        strokeDasharray="3 2"
      />
      <text
        x="42"
        y={thY + 7}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        +40
      </text>
      <text
        x="42"
        y={tgLineY + 3}
        textAnchor="end"
        fontSize="7.5"
        fontWeight="700"
        fill="var(--warn-ink)"
      >
        −130
      </text>
      <text
        x="42"
        y={thY + thH}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        −196
      </text>
      {thermalTrace && thermalTrace.length > 1 ? (
        <polyline
          points={thermalPolyline}
          fill="none"
          stroke={
            effectiveWarmAlert
              ? "var(--legend-secondary)"
              : "var(--legend-tertiary)"
          }
          strokeWidth="2"
        />
      ) : (
        <text
          x={plotX + plotW / 2}
          y={thY + thH / 2 + 3}
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Run cooling/warming sweep to plot T(t)
        </text>
      )}
      <text
        x={plotX + plotW}
        y={thY + thH + 11}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        {devitOpacity !== null
          ? `Devit opacity ${devitOpacity.toFixed(3)} (cap 0.12)`
          : "Time (0 – 35 s)"}
      </text>

      {/* Top-right card: Dewar Gradient & Warming Rate */}
      <rect
        x="348"
        y="10"
        width="278"
        height="98"
        rx="6"
        fill={themeFill(thermalCardState)}
        stroke={adaptiveThemeStroke(thermalCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="24"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Dewar ΔT &amp; Warming Rate
      </text>
      <text
        x="616"
        y="24"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(scopeState)}
      >
        {benchParked
          ? "DEWAR SEALED"
          : scopeVerified
            ? "CRYO PPE OK"
            : "VERIFY PPE"}
      </text>

      <ThresholdBar
        x={barX}
        y={41}
        width={barW}
        height={11}
        label="Dewar ΔT (cap 12 °C)"
        readout={
          dewarGradC !== null
            ? `${dewarGradC.toFixed(1)} °C${dewarAlert ? " >Tg ALERT!" : ""}`
            : "pending"
        }
        readoutFill={dewarAlert ? "var(--alert-ink)" : "var(--graph-text)"}
        fillWidth={dewarGradC !== null ? gradFillW : null}
        fillColor={dewarAlert ? "var(--legend-secondary)" : "var(--pine)"}
        thresholdX={gradCapX}
      />

      <ThresholdBar
        x={barX}
        y={75}
        width={barW}
        height={11}
        label="Warming Rate (floor 2500)"
        readout={
          warmRate !== null
            ? `${warmRate.toFixed(0)} °C/m${warmDone && !bathValid ? (overBath ? " OVER-TEMP" : " UNDER-TEMP") : effectiveWarmAlert ? " SUBCRITICAL!" : ""}`
            : "pending"
        }
        readoutFill={
          warmDone && !bathValid
            ? "var(--warn-ink)"
            : effectiveWarmAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={warmRate !== null ? warmFillW : null}
        fillColor={
          effectiveWarmAlert
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
        thresholdX={warmFloorX}
      />

      {/* Bottom-right card: Dilution Swelling & Vitreous Ice Audit */}
      <rect
        x="348"
        y="114"
        width="278"
        height="96"
        rx="6"
        fill={themeFill(recoveryCardState)}
        stroke={adaptiveThemeStroke(recoveryCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="128"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        CPA Swell &amp; Vitreous Ice
      </text>
      <text
        x="616"
        y="128"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(recoveryCardState)}
      >
        {dilDone && !stepsValid
          ? overSteps
            ? "OVER-STEPS"
            : "UNDER-STEPS"
          : effectiveDilAlert
            ? "SWELL INJURY!"
            : iceAlert
              ? "ICE NUCLEATED!"
              : dilPass && clarPass
                ? "RECOVERY OK"
                : "pending"}
      </text>

      <ThresholdBar
        x={barX}
        y={145}
        width={barW}
        height={11}
        label="Peak Swell Vmax/V0 (cap 1.35)"
        readout={
          maxSwell !== null
            ? `${maxSwell.toFixed(2)}${dilDone && !stepsValid ? (overSteps ? " OVER-STEPS" : " UNDER-STEPS") : effectiveDilAlert ? " SWELL!" : ""}`
            : "—"
        }
        readoutFill={
          dilDone && !stepsValid
            ? "var(--warn-ink)"
            : effectiveDilAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={maxSwell !== null ? swellFillW : null}
        fillColor={
          effectiveDilAlert ? "var(--legend-secondary)" : "var(--pine)"
        }
        thresholdX={swellCapX}
      />

      <text
        x="358"
        y="186"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(recoveryCardState)}
      >
        {`${icePct !== null ? `Ice ${icePct.toFixed(1)}%` : "Ice pending"} · ${clarityPct !== null ? `Clarity ${clarityPct.toFixed(1)}%` : "Clarity pending"}`}
      </text>
      <text x="358" y="201" fontSize="7.8" fill="var(--muted)">
        {benchParked
          ? "Dewar lid sealed · warming bath OFF · vapor safe"
          : "Targets: upper ≤ −145 °C · warm ≥ 2500 · ice ≤ 5%"}
      </text>
    </>
  );

  return {
    heading: "Synthetic vitrification, warming rate & osmotic-shock schematic",
    caption:
      "Displays live CPA osmotic V/V₀ curve, vitrification cooling/warming T(t) trace against Tg (−130 °C), dewar ΔT and critical warming-rate gauges, and dilution swelling and vitreous ice indicators derived strictly from visible telemetry.",
    badges,
    svg,
  };
}

/* 2. UHV Pumpdown, RGA Leak Diagnostics & Cryostat MLI Boil-Off ----------- */

export function buildUhvRgaCryostatView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic UHV pumpdown, RGA");
  const scopeRaw =
    bench.get("UHV interlocks & cryostat scope") ??
    "NOT VERIFIED (UHV interlocks, relief valves & non-operational scope pending)";

  const scopeVerified = scopeRaw.startsWith("VERIFIED");
  const benchParked = scopeRaw.startsWith("PARKED SAFE");
  const scopeState: BadgeState = scopeVerified || benchParked ? "ok" : "warn";

  const crossData = readoutData(run.log, "run_roughing_turbo_crossover");
  const rgaData = readoutData(run.log, "scan_rga_residual_gas_spectrum");
  const bakeData = readoutData(run.log, "run_chamber_bakeout_ramp");
  const cryoData = readoutData(run.log, "audit_cryostat_mli_thermal_shield");
  const rorData = readoutData(run.log, "run_isolation_rate_of_rise_test");

  // Roughing-to-turbo crossover
  const crossDone = crossData !== undefined;
  const baseNtorr = finiteNumber(crossData?.base_pressure_ntorr);
  const pressureAlert = crossData?.pressure_alert === true;
  const overCross = crossData?.over_crossover === true;
  const underCross = crossData?.under_crossover === true;
  const crossValid =
    typeof crossData?.crossover_valid === "boolean"
      ? crossData.crossover_valid
      : crossDone && !overCross && !underCross;
  const effectiveCrossAlert = crossValid && pressureAlert;
  const crossPass =
    typeof crossData?.crossover_pass === "boolean"
      ? crossData.crossover_pass
      : crossDone && crossValid && !pressureAlert;

  // RGA spectrum
  const rgaDone = rgaData !== undefined;
  const heNtorr = finiteNumber(rgaData?.he_mz4_ntorr);
  const n2Ntorr = finiteNumber(rgaData?.n2_mz28_ntorr);
  const o2Ntorr = finiteNumber(rgaData?.o2_mz32_ntorr);
  const realLeakAlert = rgaData?.real_leak_alert === true;
  const virtualLeakAlert = rgaData?.virtual_leak_alert === true;
  const overEv = rgaData?.over_ev === true;
  const underEv = rgaData?.under_ev === true;
  const evValid =
    typeof rgaData?.ev_valid === "boolean"
      ? rgaData.ev_valid
      : rgaDone && !overEv && !underEv;
  const effectiveRealLeak = evValid && realLeakAlert;
  const effectiveVirtualLeak = evValid && virtualLeakAlert;
  const effectiveRgaAlert = effectiveRealLeak || effectiveVirtualLeak;
  const rgaPass =
    typeof rgaData?.rga_pass === "boolean"
      ? rgaData.rga_pass
      : rgaDone && evValid && !realLeakAlert && !virtualLeakAlert;

  // Chamber bakeout
  const bakeDone = bakeData !== undefined;
  const bakeAlert = bakeData?.bakeout_alert === true;
  const overBake = bakeData?.over_temp === true;
  const underBake = bakeData?.under_temp === true;
  const bakeValid =
    typeof bakeData?.temp_valid === "boolean"
      ? bakeData.temp_valid
      : bakeDone && !overBake && !underBake;
  const effectiveBakeAlert = bakeValid && bakeAlert;
  const bakePass =
    typeof bakeData?.bakeout_pass === "boolean"
      ? bakeData.bakeout_pass
      : bakeDone && bakeValid && !bakeAlert;

  // Cryostat MLI thermal shield
  const cryoDone = cryoData !== undefined;
  const shieldK = finiteNumber(cryoData?.shield_temp_k);
  const heatMw = finiteNumber(cryoData?.parasitic_heat_mw);
  const boiloffLh = finiteNumber(cryoData?.boiloff_l_hr);
  const cryoAlert = cryoData?.cryostat_alert === true;
  const cryoPass =
    typeof cryoData?.cryostat_pass === "boolean"
      ? cryoData.cryostat_pass
      : cryoDone && !cryoAlert;

  // Isolation rate-of-rise
  const rorDone = rorData !== undefined;
  const rorRate = finiteNumber(rorData?.ror_ntorr_min);
  const rorAlert = rorData?.ror_alert === true;
  const rorPass =
    typeof rorData?.ror_pass === "boolean"
      ? rorData.ror_pass
      : rorDone && !rorAlert;

  // Stage states (out-of-window warnings gated ahead of hardware faults)
  const crossStageState: BadgeState =
    (crossDone && !crossValid) || (bakeDone && !bakeValid)
      ? "warn"
      : effectiveCrossAlert || effectiveBakeAlert
        ? "alert"
        : crossPass && (!bakeDone || bakePass)
          ? "ok"
          : "neutral";

  const rgaStageState: BadgeState =
    rgaDone && !evValid
      ? "warn"
      : effectiveRgaAlert || rorAlert
        ? "alert"
        : rgaPass && (!rorDone || rorPass)
          ? "ok"
          : "neutral";

  const cryoStageState: BadgeState = !cryoDone
    ? "neutral"
    : cryoAlert
      ? "alert"
      : cryoPass
        ? "ok"
        : "alert";

  const leftCardState: BadgeState =
    (crossDone && !crossValid) || (rgaDone && !evValid)
      ? "warn"
      : effectiveCrossAlert || effectiveRgaAlert
        ? "alert"
        : crossPass && rgaPass
          ? "ok"
          : "neutral";

  const rightCardState: BadgeState = cryoStageState;

  // Threshold bars
  const leftBarX = 24;
  const leftBarW = 282;
  const baseMax = 100.0;
  const baseCapX = leftBarX + (10.0 / baseMax) * leftBarW;
  const baseFillW =
    baseNtorr !== null
      ? (Math.min(baseMax, Math.max(0, baseNtorr)) / baseMax) * leftBarW
      : 0;

  const n2Max = 60.0;
  const n2CapX = leftBarX + (5.0 / n2Max) * leftBarW;
  const n2FillW =
    n2Ntorr !== null
      ? (Math.min(n2Max, Math.max(0, n2Ntorr)) / n2Max) * leftBarW
      : 0;

  const rightBarX = 338;
  const rightBarW = 278;
  const shMin = 70.0;
  const shMax = 145.0;
  const shCapX = rightBarX + ((85.0 - shMin) / (shMax - shMin)) * rightBarW;
  const shFillW =
    shieldK !== null
      ? ((Math.min(shMax, Math.max(shMin, shieldK)) - shMin) /
          (shMax - shMin)) *
        rightBarW
      : 0;

  const boilMax = 1.35;
  const boilCapX = rightBarX + (0.25 / boilMax) * rightBarW;
  const boilFillW =
    boiloffLh !== null
      ? (Math.min(boilMax, Math.max(0, boiloffLh)) / boilMax) * rightBarW
      : 0;

  // Badges
  let crossBakeLabel = "UHV & Bakeout: pending";
  let crossBakeState: BadgeState = "neutral";
  if (crossDone && !crossValid) {
    crossBakeLabel = overCross
      ? "Crossover: OVER-PRESSURE (>80 mTorr)"
      : "Crossover: UNDER-PRESSURE (<10 mTorr)";
    crossBakeState = "warn";
  } else if (bakeDone && !bakeValid) {
    crossBakeLabel = overBake
      ? "Bakeout: OVER-TEMP (>150 °C)"
      : "Bakeout: UNDER-TEMP (<110 °C)";
    crossBakeState = "warn";
  } else if (effectiveCrossAlert || effectiveBakeAlert) {
    crossBakeLabel = `UHV Pressure: HIGH BASE (${baseNtorr !== null ? `${baseNtorr.toFixed(1)} nTorr` : ">10 nTorr"})`;
    crossBakeState = "alert";
  } else if (crossDone && bakeDone && crossPass && bakePass) {
    crossBakeLabel = `UHV & Bakeout: PASS${baseNtorr !== null ? ` (${baseNtorr.toFixed(1)} nTorr)` : ""}`;
    crossBakeState = "ok";
  } else if (crossDone && crossPass) {
    crossBakeLabel = "Crossover: PASS · Bakeout: pending";
    crossBakeState = "neutral";
  }

  let rgaRorLabel = "RGA & RoR: pending";
  let rgaRorState: BadgeState = "neutral";
  if (rgaDone && !evValid) {
    rgaRorLabel = overEv
      ? "RGA Ionizer: OVER-EV (>90 eV)"
      : "RGA Ionizer: UNDER-EV (<50 eV)";
    rgaRorState = "warn";
  } else if (effectiveRealLeak) {
    rgaRorLabel = `RGA: REAL AIR LEAK (He ${heNtorr !== null ? `${heNtorr.toFixed(1)}` : ">2"} · O₂ ${o2Ntorr !== null ? `${o2Ntorr.toFixed(1)}` : ">1.5"})`;
    rgaRorState = "alert";
  } else if (effectiveVirtualLeak) {
    rgaRorLabel = `RGA: VIRTUAL LEAK (N₂ ${n2Ntorr !== null ? `${n2Ntorr.toFixed(1)} nTorr` : ">5"} · no He)`;
    rgaRorState = "alert";
  } else if (rorAlert) {
    rgaRorLabel = `Isolation RoR: ELEVATED (${rorRate !== null ? `${rorRate.toFixed(1)} nTorr/m` : ">5"})`;
    rgaRorState = "alert";
  } else if (rgaDone && rorDone && rgaPass && rorPass) {
    rgaRorLabel = `RGA & RoR: PASS${rorRate !== null ? ` (${rorRate.toFixed(1)} nTorr/m)` : ""}`;
    rgaRorState = "ok";
  } else if (rgaDone && rgaPass) {
    rgaRorLabel = "RGA: PASS · RoR: pending";
    rgaRorState = "neutral";
  }

  let cryoBadgeLabel = "Cryostat MLI: pending";
  if (cryoAlert) {
    cryoBadgeLabel = `Cryostat: MLI SHORT (${shieldK !== null ? `${shieldK.toFixed(0)} K` : ">85 K"}${boiloffLh !== null ? ` · ${boiloffLh.toFixed(2)} L/h` : ""})`;
  } else if (cryoPass) {
    cryoBadgeLabel = `Cryostat MLI: PASS${shieldK !== null ? ` (${shieldK.toFixed(1)} K)` : ""}`;
  }

  const badges: StatusBadge[] = [
    {
      label: benchParked
        ? "UHV Bench: PARKED SAFE"
        : scopeVerified
          ? "UHV Interlocks: VERIFIED"
          : "UHV Interlocks: Unverified",
      state: scopeState,
    },
    { label: crossBakeLabel, state: crossBakeState },
    { label: rgaRorLabel, state: rgaRorState },
    { label: cryoBadgeLabel, state: cryoStageState },
  ];

  const svg = (
    <>
      <desc>
        {`3-stage UHV pumpdown, quadrupole RGA m/z 4/18/28/32 leak diagnostics, and superconducting cryostat MLI thermal-shield schematic with threshold gauges derived strictly from visible bench telemetry. ${badges.map((b) => b.label).join(". ")}.`}
      </desc>
      <rect
        x="1"
        y="1"
        width="638"
        height="218"
        rx="8"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />

      {/* Top card: 3-Stage UHV & Cryostat Train */}
      <rect
        x="14"
        y="10"
        width="612"
        height="102"
        rx="6"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1.4"
      />
      <text
        x="24"
        y="24"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        UHV, RGA &amp; Cryostat Train
      </text>
      <text
        x="616"
        y="24"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(scopeState)}
      >
        {benchParked
          ? "RGA OFF · VALVES SAFE"
          : scopeVerified
            ? "UHV INTERLOCKS OK"
            : "VERIFY UHV SCOPE FIRST"}
      </text>

      <FlowsheetStage
        x={24}
        width={182}
        title="1. UHV Crossover"
        metricText={
          baseNtorr !== null
            ? `Base ${baseNtorr.toFixed(1)} nTorr`
            : "pumpdown pending"
        }
        stageState={crossStageState}
        pillState={crossStageState}
        pillText={
          crossDone && !crossValid
            ? overCross
              ? "OVER-CROSSOVER"
              : "UNDER-CROSSOVER"
            : bakeDone && !bakeValid
              ? overBake
                ? "OVER-TEMP BAKE"
                : "UNDER-TEMP BAKE"
              : effectiveCrossAlert || effectiveBakeAlert
                ? "HIGH BASE P!"
                : crossPass
                  ? "BASE ≤ 10 nTorr"
                  : "Cap ≤ 10 nTorr"
        }
      />

      <FlowsheetStage
        x={224}
        width={192}
        title="2. RGA He/N₂/O₂"
        metricText={
          heNtorr !== null && n2Ntorr !== null
            ? `He ${heNtorr.toFixed(1)} · N₂ ${n2Ntorr.toFixed(1)} nTorr`
            : "RGA scan pending"
        }
        stageState={rgaStageState}
        pillState={rgaStageState}
        pillText={
          rgaDone && !evValid
            ? overEv
              ? "OVER-EV (>90)"
              : "UNDER-EV (<50)"
            : effectiveRealLeak
              ? "REAL AIR LEAK!"
              : effectiveVirtualLeak
                ? "VIRTUAL LEAK!"
                : rgaPass
                  ? "RGA SPECTRUM OK"
                  : "He ≤ 2 · N₂ ≤ 5"
        }
      />

      <FlowsheetStage
        x={434}
        width={182}
        title="3. Cryostat MLI"
        metricText={
          shieldK !== null && boiloffLh !== null
            ? `${shieldK.toFixed(1)} K · ${boiloffLh.toFixed(2)} L/h`
            : "MLI shield pending"
        }
        stageState={cryoStageState}
        pillState={cryoStageState}
        pillText={
          cryoAlert
            ? "MLI SHORT!"
            : cryoPass
              ? `PASS (${heatMw !== null ? `${heatMw.toFixed(0)} mW` : "OK"})`
              : "≤ 85 K · ≤ 0.25 L/h"
        }
      />

      {/* Bottom-left card: UHV Base Pressure & RGA N2 */}
      <rect
        x="14"
        y="118"
        width="304"
        height="92"
        rx="6"
        fill={themeFill(leftCardState)}
        stroke={adaptiveThemeStroke(leftCardState)}
        strokeWidth="1.4"
      />
      <text
        x="24"
        y="132"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        UHV Base P &amp; RGA He/N₂
      </text>

      <ThresholdBar
        x={leftBarX}
        y={147}
        width={leftBarW}
        height={11}
        label="UHV Base P (cap 10 nTorr)"
        readout={
          baseNtorr !== null
            ? `${baseNtorr.toFixed(1)} nTorr${crossDone && !crossValid ? (overCross ? " OVER-CR" : " UNDER-CR") : effectiveCrossAlert ? " HIGH!" : ""}`
            : "—"
        }
        readoutFill={
          crossDone && !crossValid
            ? "var(--warn-ink)"
            : effectiveCrossAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={baseNtorr !== null ? baseFillW : null}
        fillColor={
          effectiveCrossAlert ? "var(--legend-secondary)" : "var(--pine)"
        }
        thresholdX={baseCapX}
      />

      <ThresholdBar
        x={leftBarX}
        y={180}
        width={leftBarW}
        height={11}
        label="RGA m/z 28 N₂ (cap 5 nTorr)"
        readout={
          n2Ntorr !== null
            ? `${n2Ntorr.toFixed(1)} nTorr${rgaDone && !evValid ? (overEv ? " OVER-EV" : " UNDER-EV") : effectiveRealLeak ? " AIR LEAK!" : effectiveVirtualLeak ? " VIRTUAL!" : ""}`
            : "—"
        }
        readoutFill={
          rgaDone && !evValid
            ? "var(--warn-ink)"
            : effectiveRgaAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={n2Ntorr !== null ? n2FillW : null}
        fillColor={
          effectiveRgaAlert
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
        thresholdX={n2CapX}
      />

      {/* Bottom-right card: MLI Shield & LHe Boil-Off */}
      <rect
        x="328"
        y="118"
        width="298"
        height="92"
        rx="6"
        fill={themeFill(rightCardState)}
        stroke={adaptiveThemeStroke(rightCardState)}
        strokeWidth="1.4"
      />
      <text
        x="338"
        y="132"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        MLI Shield &amp; LHe Boil-Off
      </text>

      <ThresholdBar
        x={rightBarX}
        y={147}
        width={rightBarW}
        height={11}
        label="77 K Shield (cap 85 K)"
        readout={
          shieldK !== null
            ? `${shieldK.toFixed(1)} K${cryoAlert ? " SHORT!" : ""}`
            : "—"
        }
        readoutFill={cryoAlert ? "var(--alert-ink)" : "var(--graph-text)"}
        fillWidth={shieldK !== null ? shFillW : null}
        fillColor={cryoAlert ? "var(--legend-secondary)" : "var(--pine)"}
        thresholdX={shCapX}
      />

      <ThresholdBar
        x={rightBarX}
        y={180}
        width={rightBarW}
        height={11}
        label="LHe Boil-Off (cap 0.25 L/h)"
        readout={
          boiloffLh !== null
            ? `${boiloffLh.toFixed(2)} L/h${cryoAlert ? " HIGH!" : ""}`
            : "—"
        }
        readoutFill={cryoAlert ? "var(--alert-ink)" : "var(--graph-text)"}
        fillWidth={boiloffLh !== null ? boilFillW : null}
        fillColor={
          cryoAlert ? "var(--legend-secondary)" : "var(--legend-tertiary)"
        }
        thresholdX={boilCapX}
      />
    </>
  );

  return {
    heading: "Synthetic UHV pumpdown, RGA spectrum & cryostat MLI schematic",
    caption:
      "Displays the 3-stage UHV/cryostat bench (roughing-to-turbo base pressure, RGA He/N₂/O₂ leak signatures, and 77 K MLI shield heat load & boil-off) derived strictly from visible bench telemetry.",
    badges,
    svg,
  };
}

/* 3. RF VNA SOLT Calibration, S11 Stub Matching & Enclosure EMI ----------- */

export function buildRfVnaEmiView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic RF VNA S₁₁ matching");
  const scopeRaw =
    bench.get("ESD strap, RF power cap & scope") ??
    "NOT VERIFIED (ESD strap, RF power cap & non-operational scope pending)";

  const scopeVerified = scopeRaw.startsWith("VERIFIED");
  const benchParked = scopeRaw.startsWith("PARKED SAFE");
  const scopeState: BadgeState = scopeVerified || benchParked ? "ok" : "warn";

  const soltData = readoutData(run.log, "verify_vna_solt_cal_plane");
  const s11Data = readoutData(run.log, "sweep_s11_vswr_stub_match");
  const deembData = readoutData(run.log, "measure_coax_fixture_deembed");
  const emiData = readoutData(run.log, "scan_enclosure_emi_ground_loop");
  const impData = readoutData(run.log, "audit_smith_impedance_margin");

  // SOLT calibration plane check
  const soltDone = soltData !== undefined;
  const loadS11Db = finiteNumber(soltData?.load_s11_db);
  const phaseErrDeg = finiteNumber(soltData?.phase_error_deg);
  const soltAlert = soltData?.solt_alert === true;
  const overPwr = soltData?.over_power === true;
  const underPwr = soltData?.under_power === true;
  const pwrValid =
    typeof soltData?.power_valid === "boolean"
      ? soltData.power_valid
      : soltDone && !overPwr && !underPwr;
  const effectiveSoltAlert = pwrValid && soltAlert;
  const soltPass =
    typeof soltData?.solt_pass === "boolean"
      ? soltData.solt_pass
      : soltDone && pwrValid && !soltAlert;

  // S11 & VSWR stub sweep
  const s11Done = s11Data !== undefined;
  const minS11Db = finiteNumber(s11Data?.min_s11_db);
  const vswr = finiteNumber(s11Data?.vswr);
  const mismatchAlert = s11Data?.mismatch_alert === true;
  const overStub = s11Data?.over_stub === true;
  const underStub = s11Data?.under_stub === true;
  const stubValid =
    typeof s11Data?.stub_valid === "boolean"
      ? s11Data.stub_valid
      : s11Done && !overStub && !underStub;
  const effectiveMismatchAlert = stubValid && mismatchAlert;
  const s11Pass =
    typeof s11Data?.s11_pass === "boolean"
      ? s11Data.s11_pass
      : s11Done && stubValid && !mismatchAlert;

  const s11Sweep: S11Point[] | null = Array.isArray(s11Data?.s11_sweep)
    ? s11Data.s11_sweep
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const freqGhz = finiteNumber(rec.freq_ghz);
          const s11Db = finiteNumber(rec.s11_db);
          if (freqGhz === null || s11Db === null) return null;
          return { freq_ghz: freqGhz, s11_db: s11Db };
        })
        .filter((pt): pt is S11Point => pt !== null && pt.freq_ghz > 0)
    : null;

  // Coax/fixture de-embedding
  const deembDone = deembData !== undefined;
  const deembResidDb = finiteNumber(deembData?.deembed_residual_db);
  const deembAlert = deembData?.deembed_alert === true;
  const overIfbw = deembData?.over_ifbw === true;
  const underIfbw = deembData?.under_ifbw === true;
  const ifbwValid =
    typeof deembData?.ifbw_valid === "boolean"
      ? deembData.ifbw_valid
      : deembDone && !overIfbw && !underIfbw;
  const effectiveDeembAlert = ifbwValid && deembAlert;
  const deembPass =
    typeof deembData?.deembed_pass === "boolean"
      ? deembData.deembed_pass
      : deembDone && ifbwValid && !deembAlert;

  // Shielded-enclosure EMI scan
  const emiDone = emiData !== undefined;
  const noiseFloorDbm = finiteNumber(emiData?.noise_floor_dbm);
  const peakSpurDbm = finiteNumber(emiData?.peak_spur_dbm);
  const emiAlert = emiData?.emi_alert === true;
  const emiPass =
    typeof emiData?.emi_pass === "boolean"
      ? emiData.emi_pass
      : emiDone && !emiAlert;

  const emiSpectrum: EmiPoint[] | null = Array.isArray(emiData?.emi_spectrum)
    ? emiData.emi_spectrum
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const freqMhz = finiteNumber(rec.freq_mhz);
          const levelDbm = finiteNumber(rec.level_dbm);
          if (freqMhz === null || levelDbm === null) return null;
          return { freq_mhz: freqMhz, level_dbm: levelDbm };
        })
        .filter((pt): pt is EmiPoint => pt !== null && pt.freq_mhz > 0)
    : null;

  // Smith 50 Ohm impedance audit
  const impDone = impData !== undefined;
  const zErrOhm = finiteNumber(impData?.z_error_ohm);
  const impAlert = impData?.impedance_alert === true;
  const impPass =
    typeof impData?.impedance_pass === "boolean"
      ? impData.impedance_pass
      : impDone && !impAlert;

  // Card states
  const traceCardState: BadgeState =
    s11Done && !stubValid
      ? "warn"
      : effectiveMismatchAlert || emiAlert
        ? "alert"
        : s11Pass && emiPass
          ? "ok"
          : "neutral";

  const matchCardState: BadgeState =
    (soltDone && !pwrValid) || (s11Done && !stubValid)
      ? "warn"
      : effectiveSoltAlert || effectiveMismatchAlert
        ? "alert"
        : soltPass && s11Pass
          ? "ok"
          : "neutral";

  const emiCardState: BadgeState =
    deembDone && !ifbwValid
      ? "warn"
      : effectiveDeembAlert || emiAlert || impAlert
        ? "alert"
        : deembPass && emiPass && (!impDone || impPass)
          ? "ok"
          : "neutral";

  // Left card dual plots
  const plotX = 46;
  const plotW = 280;

  // Top subplot: S11 sweep (2.00..2.92 GHz, -35..0 dB)
  const sPlotY = 32;
  const sPlotH = 68;
  const sx = (f: number) =>
    plotX + ((Math.min(2.92, Math.max(2.0, f)) - 2.0) / 0.92) * plotW;
  const sy = (db: number) =>
    sPlotY + sPlotH - ((Math.min(0, Math.max(-35, db)) + 35) / 35) * sPlotH;
  const s11LimitY = sy(-15.0);
  const s11Polyline =
    s11Sweep && s11Sweep.length > 1
      ? s11Sweep
          .map(
            (pt) => `${sx(pt.freq_ghz).toFixed(1)},${sy(pt.s11_db).toFixed(1)}`,
          )
          .join(" ")
      : "";

  // Bottom subplot: EMI spectrum (10..240 MHz, -105..-35 dBm)
  const ePlotY = 124;
  const ePlotH = 68;
  const ex = (f: number) =>
    plotX + ((Math.min(240, Math.max(10, f)) - 10) / 230) * plotW;
  const ey = (dbm: number) =>
    ePlotY +
    ePlotH -
    ((Math.min(-35, Math.max(-105, dbm)) + 105) / 70) * ePlotH;
  const emiLimitY = ey(-75.0);
  const emiPolyline =
    emiSpectrum && emiSpectrum.length > 1
      ? emiSpectrum
          .map(
            (pt) =>
              `${ex(pt.freq_mhz).toFixed(1)},${ey(pt.level_dbm).toFixed(1)}`,
          )
          .join(" ")
      : "";

  // Right threshold bars
  const barX = 358;
  const barW = 258;
  const phaseMax = 18.0;
  const phaseCapX = barX + (2.5 / phaseMax) * barW;
  const phaseFillW =
    phaseErrDeg !== null
      ? (Math.min(phaseMax, Math.max(0, phaseErrDeg)) / phaseMax) * barW
      : 0;

  const vswrMin = 1.0;
  const vswrMax = 4.5;
  const vswrCapX = barX + ((1.45 - vswrMin) / (vswrMax - vswrMin)) * barW;
  const vswrFillW =
    vswr !== null
      ? ((Math.min(vswrMax, Math.max(vswrMin, vswr)) - vswrMin) /
          (vswrMax - vswrMin)) *
        barW
      : 0;

  const deembMax = 1.5;
  const deembCapX = barX + (0.25 / deembMax) * barW;
  const deembFillW =
    deembResidDb !== null
      ? (Math.min(deembMax, Math.max(0, deembResidDb)) / deembMax) * barW
      : 0;

  // Badges (out-of-window warnings gated ahead of fault badges)
  let soltDeembLabel = "SOLT & De-Embed: pending";
  let soltDeembState: BadgeState = "neutral";
  if (soltDone && !pwrValid) {
    soltDeembLabel = overPwr
      ? "VNA Power: OVER-POWER (>0 dBm)"
      : "VNA Power: UNDER-POWER (<-15 dBm)";
    soltDeembState = "warn";
  } else if (deembDone && !ifbwValid) {
    soltDeembLabel = overIfbw
      ? "VNA IFBW: OVER-IFBW (>1000 Hz)"
      : "VNA IFBW: UNDER-IFBW (<100 Hz)";
    soltDeembState = "warn";
  } else if (effectiveSoltAlert || effectiveDeembAlert) {
    soltDeembLabel = `VNA: CAL PLANE DRIFT (${loadS11Db !== null ? `${loadS11Db.toFixed(1)} dB` : ">-35 dB"}${deembResidDb !== null ? ` · ${deembResidDb.toFixed(2)} dB` : ""})`;
    soltDeembState = "alert";
  } else if (soltDone && deembDone && soltPass && deembPass) {
    soltDeembLabel = `SOLT & De-Embed: PASS${loadS11Db !== null ? ` (${loadS11Db.toFixed(0)} dB)` : ""}`;
    soltDeembState = "ok";
  } else if (soltDone && soltPass) {
    soltDeembLabel = "SOLT: PASS · De-Embed: pending";
    soltDeembState = "neutral";
  }

  let s11ImpLabel = "S₁₁ & Smith Z: pending";
  let s11ImpState: BadgeState = "neutral";
  if (s11Done && !stubValid) {
    s11ImpLabel = overStub
      ? "Stub Offset: OVER-STUB (>18 mm)"
      : "Stub Offset: UNDER-STUB (<8 mm)";
    s11ImpState = "warn";
  } else if (effectiveMismatchAlert || impAlert) {
    s11ImpLabel = `DUT: STUB MISMATCH (${minS11Db !== null ? `${minS11Db.toFixed(1)} dB` : ">-15 dB"}${vswr !== null ? ` · VSWR ${vswr.toFixed(2)}` : ""})`;
    s11ImpState = "alert";
  } else if (s11Done && impDone && s11Pass && impPass) {
    s11ImpLabel = `S₁₁ & Smith Z: PASS${minS11Db !== null ? ` (${minS11Db.toFixed(1)} dB)` : ""}`;
    s11ImpState = "ok";
  } else if (s11Done && s11Pass) {
    s11ImpLabel = "S₁₁ Match: PASS · Smith Z: pending";
    s11ImpState = "neutral";
  }

  let emiLabel = "Enclosure EMI: pending";
  let emiState: BadgeState = "neutral";
  if (emiAlert) {
    emiLabel = `Enclosure: GROUND-LOOP EMI (${peakSpurDbm !== null ? `${peakSpurDbm.toFixed(0)} dBm` : ">-75 dBm"})`;
    emiState = "alert";
  } else if (emiPass) {
    emiLabel = `Enclosure EMI: PASS${noiseFloorDbm !== null ? ` (${noiseFloorDbm.toFixed(0)} dBm)` : ""}`;
    emiState = "ok";
  }

  const badges: StatusBadge[] = [
    {
      label: benchParked
        ? "VNA Bench: PARKED SAFE"
        : scopeVerified
          ? "ESD & 0 dBm Cap: VERIFIED"
          : "ESD & 0 dBm Cap: Unverified",
      state: scopeState,
    },
    { label: soltDeembLabel, state: soltDeembState },
    { label: s11ImpLabel, state: s11ImpState },
    { label: emiLabel, state: emiState },
  ];

  const svg = (
    <>
      <desc>
        {`RF VNA SOLT calibration, 2.40 GHz S11 stub matching, coax fixture de-embedding, and shielded-enclosure EMI schematic derived strictly from visible bench telemetry. ${badges.map((b) => b.label).join(". ")}.`}
      </desc>
      <rect
        x="1"
        y="1"
        width="638"
        height="218"
        rx="8"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />

      {/* Left card: S11 Reflection Sweep & Shielded EMI Spectrum */}
      <rect
        x="14"
        y="10"
        width="324"
        height="200"
        rx="6"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(traceCardState)}
        strokeWidth="1.4"
      />
      <text
        x="24"
        y="24"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        S₁₁ Sweep &amp; EMI Spectrum
      </text>
      <text
        x="328"
        y="24"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(traceCardState)}
      >
        {s11Done && !stubValid
          ? overStub
            ? "OVER-STUB"
            : "UNDER-STUB"
          : effectiveMismatchAlert
            ? "STUB MISMATCH!"
            : emiAlert
              ? "GROUND-LOOP EMI!"
              : minS11Db !== null
                ? `S₁₁ ${minS11Db.toFixed(1)} dB`
                : "VNA standby"}
      </text>

      {/* Top subplot: S11 sweep */}
      <rect
        x={plotX}
        y={sPlotY}
        width={plotW}
        height={sPlotH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      <line
        x1={plotX}
        y1={s11LimitY.toFixed(1)}
        x2={plotX + plotW}
        y2={s11LimitY.toFixed(1)}
        stroke="var(--paper)"
        strokeWidth="3.2"
      />
      <line
        x1={plotX}
        y1={s11LimitY.toFixed(1)}
        x2={plotX + plotW}
        y2={s11LimitY.toFixed(1)}
        stroke="var(--warn-ink)"
        strokeWidth="1.4"
        strokeDasharray="3 2"
      />
      <text
        x="42"
        y={sPlotY + 7}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        0 dB
      </text>
      <text
        x="42"
        y={s11LimitY + 3}
        textAnchor="end"
        fontSize="7.5"
        fontWeight="700"
        fill="var(--warn-ink)"
      >
        −15
      </text>
      <text
        x="42"
        y={sPlotY + sPlotH}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        −35
      </text>
      {s11Sweep && s11Sweep.length > 1 ? (
        <polyline
          points={s11Polyline}
          fill="none"
          stroke={
            effectiveMismatchAlert ? "var(--legend-secondary)" : "var(--pine)"
          }
          strokeWidth="2"
        />
      ) : (
        <text
          x={plotX + plotW / 2}
          y={sPlotY + sPlotH / 2 + 3}
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Sweep DUT stub to plot |S₁₁| (2.0–2.9 GHz)
        </text>
      )}
      <text
        x={plotX + plotW}
        y={sPlotY + sPlotH + 10}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        2.00 – 2.92 GHz (match ≤ −15 dB)
      </text>

      {/* Bottom subplot: Shielded Enclosure EMI Spectrum */}
      <text
        x={plotX}
        y={ePlotY - 4}
        fontSize="8"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        Enclosure EMI (10–240 MHz) [−75 dBm cap]
      </text>
      <rect
        x={plotX}
        y={ePlotY}
        width={plotW}
        height={ePlotH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      <line
        x1={plotX}
        y1={emiLimitY.toFixed(1)}
        x2={plotX + plotW}
        y2={emiLimitY.toFixed(1)}
        stroke="var(--paper)"
        strokeWidth="3.2"
      />
      <line
        x1={plotX}
        y1={emiLimitY.toFixed(1)}
        x2={plotX + plotW}
        y2={emiLimitY.toFixed(1)}
        stroke="var(--warn-ink)"
        strokeWidth="1.4"
        strokeDasharray="3 2"
      />
      <text
        x="42"
        y={ePlotY + 7}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        −35
      </text>
      <text
        x="42"
        y={emiLimitY + 3}
        textAnchor="end"
        fontSize="7.5"
        fontWeight="700"
        fill="var(--warn-ink)"
      >
        −75
      </text>
      <text
        x="42"
        y={ePlotY + ePlotH}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        −105
      </text>
      {emiSpectrum && emiSpectrum.length > 1 ? (
        <polyline
          points={emiPolyline}
          fill="none"
          stroke={
            emiAlert ? "var(--legend-secondary)" : "var(--legend-tertiary)"
          }
          strokeWidth="2"
        />
      ) : (
        <text
          x={plotX + plotW / 2}
          y={ePlotY + ePlotH / 2 + 3}
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Scan enclosure to plot EMI spectrum
        </text>
      )}
      <text
        x={plotX + plotW}
        y={ePlotY + ePlotH + 11}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        {noiseFloorDbm !== null && peakSpurDbm !== null
          ? `Floor ${noiseFloorDbm.toFixed(1)} · Spur ${peakSpurDbm.toFixed(1)} dBm`
          : "10 – 240 MHz near-field / conducted"}
      </text>

      {/* Top-right card: SOLT Plane & DUT VSWR */}
      <rect
        x="348"
        y="10"
        width="278"
        height="98"
        rx="6"
        fill={themeFill(matchCardState)}
        stroke={adaptiveThemeStroke(matchCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="24"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        SOLT Plane &amp; DUT Match
      </text>
      <text
        x="616"
        y="24"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(scopeState)}
      >
        {benchParked
          ? "RF OFF · CAPPED"
          : scopeVerified
            ? "ESD & 0 dBm OK"
            : "VERIFY ESD"}
      </text>

      <ThresholdBar
        x={barX}
        y={41}
        width={barW}
        height={11}
        label="SOLT Phase Err (cap 2.5°)"
        readout={
          phaseErrDeg !== null
            ? `${phaseErrDeg.toFixed(2)}°${soltDone && !pwrValid ? (overPwr ? " OVER-PWR" : " UNDER-PWR") : effectiveSoltAlert ? " DRIFT!" : ""}`
            : "pending"
        }
        readoutFill={
          soltDone && !pwrValid
            ? "var(--warn-ink)"
            : effectiveSoltAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={phaseErrDeg !== null ? phaseFillW : null}
        fillColor={
          effectiveSoltAlert ? "var(--legend-secondary)" : "var(--pine)"
        }
        thresholdX={phaseCapX}
      />

      <ThresholdBar
        x={barX}
        y={75}
        width={barW}
        height={11}
        label="DUT VSWR (cap 1.45)"
        readout={
          vswr !== null
            ? `${vswr.toFixed(2)}${s11Done && !stubValid ? (overStub ? " OVER-STUB" : " UNDER-STUB") : effectiveMismatchAlert ? " MISMATCH!" : ""}`
            : "pending"
        }
        readoutFill={
          s11Done && !stubValid
            ? "var(--warn-ink)"
            : effectiveMismatchAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={vswr !== null ? vswrFillW : null}
        fillColor={
          effectiveMismatchAlert
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
        thresholdX={vswrCapX}
      />

      {/* Bottom-right card: De-Embed, EMI & Smith Z */}
      <rect
        x="348"
        y="114"
        width="278"
        height="96"
        rx="6"
        fill={themeFill(emiCardState)}
        stroke={adaptiveThemeStroke(emiCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="128"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        De-Embed, EMI &amp; Smith Z
      </text>
      <text
        x="616"
        y="128"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(emiCardState)}
      >
        {deembDone && !ifbwValid
          ? overIfbw
            ? "OVER-IFBW"
            : "UNDER-IFBW"
          : effectiveDeembAlert
            ? "CAL DRIFT!"
            : emiAlert
              ? "EMI SPUR!"
              : impAlert
                ? "Z MISMATCH!"
                : deembPass && emiPass
                  ? "RF BENCH OK"
                  : "pending"}
      </text>

      <ThresholdBar
        x={barX}
        y={145}
        width={barW}
        height={11}
        label="De-Embed Resid (cap 0.25 dB)"
        readout={
          deembResidDb !== null
            ? `${deembResidDb.toFixed(3)} dB${deembDone && !ifbwValid ? (overIfbw ? " OVER-BW" : " UNDER-BW") : effectiveDeembAlert ? " DRIFT!" : ""}`
            : "—"
        }
        readoutFill={
          deembDone && !ifbwValid
            ? "var(--warn-ink)"
            : effectiveDeembAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={deembResidDb !== null ? deembFillW : null}
        fillColor={
          effectiveDeembAlert ? "var(--legend-secondary)" : "var(--pine)"
        }
        thresholdX={deembCapX}
      />

      <text
        x="358"
        y="186"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(emiCardState)}
      >
        {`${peakSpurDbm !== null ? `Spur ${peakSpurDbm.toFixed(0)} dBm` : "EMI pending"} · ${zErrOhm !== null ? `|Z−50| ${zErrOhm.toFixed(1)} Ω` : "Z pending"}`}
      </text>
      <text x="358" y="201" fontSize="7.8" fill="var(--muted)">
        {benchParked
          ? "VNA RF OFF · SMA dust caps fitted · ESD safe"
          : "Targets: SOLT ≤ −35 dB · S₁₁ ≤ −15 dB · EMI ≤ −75 dBm"}
      </text>
    </>
  );

  return {
    heading: "Synthetic RF VNA SOLT, S₁₁ stub match & enclosure EMI schematic",
    caption:
      "Displays live 2.40 GHz |S₁₁| sweep, shielded-enclosure EMI spectrum, SOLT calibration phase error, VSWR, coax de-embedding residual, and Smith 50 Ω impedance indicators derived strictly from visible bench telemetry.",
    badges,
    svg,
  };
}
