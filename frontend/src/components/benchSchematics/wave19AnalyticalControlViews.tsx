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

type RtdPoint = {
  theta: number;
  e_theta: number;
};

type AxialPoint = {
  z_frac: number;
  conversion_pct: number;
  selectivity_pct: number;
};

type StepResponsePoint = {
  t_ms: number;
  cmd_deg: number;
  enc_deg: number;
};

type ForceTracePoint = {
  t_ms: number;
  force_n: number;
};

/* 1. Catalytic Packed-Bed RTD, Pore-Diffusion & Selectivity Triage -------- */

export function buildCatalyticPackedBedView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic catalytic packed-bed RTD");
  const scopeRaw =
    bench.get("Inert tracer scope & containment") ??
    "NOT VERIFIED (inert tracer boundary & non-operational scope pending)";

  const scopeVerified = scopeRaw.startsWith("VERIFIED");
  const benchParked = scopeRaw.startsWith("PARKED SAFE");
  const scopeState: BadgeState = scopeVerified || benchParked ? "ok" : "warn";

  const dpData = readoutData(run.log, "check_baseline_pressure_drop");
  const rtdData = readoutData(run.log, "inject_inert_dye_rtd_pulse");
  const convData = readoutData(
    run.log,
    "run_surrogate_conversion_selectivity_test",
  );
  const pelletData = readoutData(
    run.log,
    "run_pellet_size_effectiveness_probe",
  );
  const betData = readoutData(run.log, "measure_bet_dispersion_assay");

  // Baseline Ergun pressure drop
  const dpDone = dpData !== undefined;
  const dpKpa = finiteNumber(dpData?.dp_kpa);
  const lowDpAlert = dpData?.low_dp_alert === true;
  const highDpAlert = dpData?.high_dp_alert === true;
  const dpAlert = lowDpAlert || highDpAlert;
  const dpPass =
    typeof dpData?.dp_pass === "boolean" ? dpData.dp_pass : dpDone && !dpAlert;

  // Inert dye RTD pulse
  const rtdDone = rtdData !== undefined;
  const peclet = finiteNumber(rtdData?.peclet_number);
  const bypassPct = finiteNumber(rtdData?.bypass_fraction_pct);
  const pecletAlert = rtdData?.peclet_alert === true;
  const bypassAlert = rtdData?.bypass_alert === true;
  const overFlow = rtdData?.over_flow === true;
  const underFlow = rtdData?.under_flow === true;
  const flowValid =
    typeof rtdData?.flow_valid === "boolean"
      ? rtdData.flow_valid
      : rtdDone && !overFlow && !underFlow;
  const effectiveRtdAlert = flowValid && (bypassAlert || pecletAlert);
  const rtdPass =
    typeof rtdData?.rtd_pass === "boolean"
      ? rtdData.rtd_pass
      : rtdDone && flowValid && !bypassAlert && !pecletAlert;

  const rtdCurve: RtdPoint[] | null = Array.isArray(rtdData?.rtd_curve)
    ? rtdData.rtd_curve
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const theta = finiteNumber(rec.theta);
          const eTheta = finiteNumber(rec.e_theta);
          if (theta === null || eTheta === null) return null;
          return { theta, e_theta: eTheta };
        })
        .filter((pt): pt is RtdPoint => pt !== null && pt.theta >= 0)
    : null;

  // Surrogate conversion & selectivity
  const convDone = convData !== undefined;
  const convPct = finiteNumber(convData?.conversion_pct);
  const selPct = finiteNumber(convData?.selectivity_pct);
  const convAlert = convData?.conversion_alert === true;
  const selAlert = convData?.selectivity_alert === true;
  const overTemp = convData?.over_temp === true;
  const underTemp = convData?.under_temp === true;
  const tempValid =
    typeof convData?.temp_valid === "boolean"
      ? convData.temp_valid
      : convDone && !overTemp && !underTemp;
  const effectiveConvAlert = tempValid && (convAlert || selAlert);
  const convPass =
    typeof convData?.conv_pass === "boolean"
      ? convData.conv_pass
      : convDone && tempValid && !convAlert && !selAlert;

  const axialProfile: AxialPoint[] | null = Array.isArray(
    convData?.axial_profile,
  )
    ? convData.axial_profile
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const zFrac = finiteNumber(rec.z_frac);
          const convZ = finiteNumber(rec.conversion_pct);
          const selZ = finiteNumber(rec.selectivity_pct);
          if (zFrac === null || convZ === null || selZ === null) return null;
          return {
            z_frac: zFrac,
            conversion_pct: convZ,
            selectivity_pct: selZ,
          };
        })
        .filter((pt): pt is AxialPoint => pt !== null && pt.z_frac >= 0)
    : null;

  // Pellet-size effectiveness probe
  const pelletDone = pelletData !== undefined;
  const eta = finiteNumber(pelletData?.effectiveness_factor);
  const weiszPrater = finiteNumber(pelletData?.weisz_prater);
  const etaAlert = pelletData?.effectiveness_alert === true;
  const wpAlert = pelletData?.weisz_prater_alert === true;
  const overPellet = pelletData?.over_pellet === true;
  const underPellet = pelletData?.under_pellet === true;
  const pelletValid =
    typeof pelletData?.pellet_valid === "boolean"
      ? pelletData.pellet_valid
      : pelletDone && !overPellet && !underPellet;
  const effectivePelletAlert = pelletValid && (etaAlert || wpAlert);
  const pelletPass =
    typeof pelletData?.pellet_pass === "boolean"
      ? pelletData.pellet_pass
      : pelletDone && pelletValid && !etaAlert && !wpAlert;

  // BET surface area & dispersion
  const betDone = betData !== undefined;
  const betArea = finiteNumber(betData?.bet_area_m2_g);
  const dispersionPct = finiteNumber(betData?.dispersion_pct);
  const betAlert =
    betData?.bet_alert === true || betData?.dispersion_alert === true;
  const betPass =
    typeof betData?.bet_pass === "boolean"
      ? betData.bet_pass
      : betDone && !betAlert;

  // Card states (out-of-window warnings gated ahead of fault attribution)
  const plotCardState: BadgeState =
    (rtdDone && !flowValid) || (convDone && !tempValid)
      ? "warn"
      : effectiveRtdAlert || effectiveConvAlert
        ? "alert"
        : rtdPass && convPass
          ? "ok"
          : "neutral";

  const hydroCardState: BadgeState =
    rtdDone && !flowValid
      ? "warn"
      : effectiveRtdAlert || dpAlert
        ? "alert"
        : rtdPass && dpPass
          ? "ok"
          : "neutral";

  const catCardState: BadgeState =
    pelletDone && !pelletValid
      ? "warn"
      : effectivePelletAlert || betAlert
        ? "alert"
        : pelletPass && betPass
          ? "ok"
          : "neutral";

  // Left card dual plots
  const plotX = 46;
  const plotW = 280;
  // Top subplot: RTD E(theta) 0..2.5 over theta 0..2.3
  const rtdPlotY = 32;
  const rtdPlotH = 68;
  const maxE =
    rtdCurve && rtdCurve.length > 0
      ? Math.max(2.0, ...rtdCurve.map((pt) => pt.e_theta))
      : 2.2;
  const rtdScaleMax = Math.ceil(maxE * 2) / 2;
  const rx = (th: number) =>
    plotX + (Math.min(2.3, Math.max(0, th)) / 2.3) * plotW;
  const ry = (e: number) =>
    rtdPlotY +
    rtdPlotH -
    (Math.min(rtdScaleMax, Math.max(0, e)) / rtdScaleMax) * rtdPlotH;
  const rtdPolyline =
    rtdCurve && rtdCurve.length > 1
      ? rtdCurve
          .map(
            (pt) => `${rx(pt.theta).toFixed(1)},${ry(pt.e_theta).toFixed(1)}`,
          )
          .join(" ")
      : "";

  // Bottom subplot: Axial Conversion & Selectivity 0..100%
  const axPlotY = 124;
  const axPlotH = 68;
  const axX = (z: number) => plotX + Math.min(1, Math.max(0, z)) * plotW;
  const axY = (pct: number) =>
    axPlotY + axPlotH - (Math.min(100, Math.max(0, pct)) / 100) * axPlotH;
  const selFloorY = axY(84.0);
  const convPolyline =
    axialProfile && axialProfile.length > 1
      ? axialProfile
          .map(
            (pt) =>
              `${axX(pt.z_frac).toFixed(1)},${axY(pt.conversion_pct).toFixed(1)}`,
          )
          .join(" ")
      : "";
  const selPolyline =
    axialProfile && axialProfile.length > 1
      ? axialProfile
          .map(
            (pt) =>
              `${axX(pt.z_frac).toFixed(1)},${axY(pt.selectivity_pct).toFixed(1)}`,
          )
          .join(" ")
      : "";

  // Right-side threshold bars
  const barX = 358;
  const barW = 258;
  const bypMax = 45.0;
  const bypCapX = barX + (10.0 / bypMax) * barW;
  const bypFillW =
    bypassPct !== null
      ? (Math.min(bypMax, Math.max(0, bypassPct)) / bypMax) * barW
      : 0;

  const dpMaxScale = 50.0;
  const dpFloorX = barX + (18.0 / dpMaxScale) * barW;
  const dpFillW =
    dpKpa !== null
      ? (Math.min(dpMaxScale, Math.max(0, dpKpa)) / dpMaxScale) * barW
      : 0;

  const etaFloorX = barX + 0.8 * barW;
  const etaFillW = eta !== null ? Math.min(1.0, Math.max(0.0, eta)) * barW : 0;

  // Badges (out-of-window parameter warnings ALWAYS gated ahead of fault badges)
  let rtdDpLabel = "ΔP & RTD Pulse: pending";
  let rtdDpState: BadgeState = "neutral";
  if (rtdDone && !flowValid) {
    rtdDpLabel = overFlow
      ? "RTD Pulse: OVER-FLOW (>120 mL/min)"
      : "RTD Pulse: UNDER-FLOW (<40 mL/min)";
    rtdDpState = "warn";
  } else if (effectiveRtdAlert) {
    rtdDpLabel = `RTD: CHANNELING BYPASS (${bypassPct !== null ? `${bypassPct.toFixed(1)}%` : ">10%"}${peclet !== null ? ` · Pe ${peclet.toFixed(0)}` : ""})`;
    rtdDpState = "alert";
  } else if (dpAlert) {
    rtdDpLabel = `Bed ΔP: ${lowDpAlert ? "LOW ΔP" : "HIGH ΔP"} (${dpKpa !== null ? `${dpKpa.toFixed(1)} kPa` : "ALERT"})`;
    rtdDpState = "alert";
  } else if (dpDone && rtdDone && dpPass && rtdPass) {
    rtdDpLabel = `ΔP & RTD: PASS${peclet !== null ? ` (Pe ${peclet.toFixed(0)})` : ""}`;
    rtdDpState = "ok";
  } else if (dpDone && dpPass) {
    rtdDpLabel = "ΔP: PASS · RTD Pulse: pending";
    rtdDpState = "neutral";
  } else if (rtdDone && rtdPass) {
    rtdDpLabel = "RTD: PASS · ΔP: pending";
    rtdDpState = "neutral";
  }

  let convPelletLabel = "Conversion & Pellet η: pending";
  let convPelletState: BadgeState = "neutral";
  if (convDone && !tempValid) {
    convPelletLabel = overTemp
      ? "Surrogate Test: OVER-TEMP (>95 °C)"
      : "Surrogate Test: UNDER-TEMP (<55 °C)";
    convPelletState = "warn";
  } else if (pelletDone && !pelletValid) {
    convPelletLabel = overPellet
      ? "Pellet Probe: OVER-SIZE (>4.0 mm)"
      : "Pellet Probe: UNDER-SIZE (<1.5 mm)";
    convPelletState = "warn";
  } else if (effectivePelletAlert) {
    convPelletLabel = `Pellet: PORE DIFFUSION (η ${eta !== null ? eta.toFixed(2) : "<0.80"}${weiszPrater !== null ? ` · Φ_WP ${weiszPrater.toFixed(1)}` : ""})`;
    convPelletState = "alert";
  } else if (effectiveConvAlert) {
    convPelletLabel = `Surrogate: LOW ${selAlert ? "SELECTIVITY" : "CONVERSION"} (${convPct !== null ? `X ${convPct.toFixed(0)}%` : "<72%"})`;
    convPelletState = "alert";
  } else if (convDone && pelletDone && convPass && pelletPass) {
    convPelletLabel = `Conv & Pellet η: PASS${eta !== null ? ` (η ${eta.toFixed(2)})` : ""}`;
    convPelletState = "ok";
  } else if (convDone && convPass) {
    convPelletLabel = "Conv/Sel: PASS · Pellet η: pending";
    convPelletState = "neutral";
  } else if (pelletDone && pelletPass) {
    convPelletLabel = "Pellet η: PASS · Conv/Sel: pending";
    convPelletState = "neutral";
  }

  let betBadgeLabel = "BET & Dispersion: pending";
  let betBadgeState: BadgeState = "neutral";
  if (betAlert) {
    betBadgeLabel = `Catalyst: SINTERING (${betArea !== null ? `${betArea.toFixed(0)} m²/g` : "<140"}${dispersionPct !== null ? ` · ${dispersionPct.toFixed(0)}%` : ""})`;
    betBadgeState = "alert";
  } else if (betPass) {
    betBadgeLabel = `BET & Dispersion: PASS${betArea !== null ? ` (${betArea.toFixed(0)} m²/g)` : ""}`;
    betBadgeState = "ok";
  }

  const badges: StatusBadge[] = [
    {
      label: benchParked
        ? "Reactor: PARKED SAFE (0 kPa)"
        : scopeVerified
          ? "Inert Scope: VERIFIED"
          : "Inert Scope: Unverified",
      state: scopeState,
    },
    { label: rtdDpLabel, state: rtdDpState },
    { label: convPelletLabel, state: convPelletState },
    { label: betBadgeLabel, state: betBadgeState },
  ];

  const svg = (
    <>
      <desc>
        {`Catalytic packed-bed bench schematic displaying aqueous dye tracer RTD E(theta) curve, axial conversion and selectivity profiles, early-bypass and Ergun ΔP gauges, and internal effectiveness factor η and BET dispersion indicators derived strictly from visible telemetry. ${badges.map((b) => b.label).join(". ")}.`}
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

      {/* Left card: Dual Plots (RTD E(theta) & Axial Conversion/Selectivity) */}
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
        Dye Tracer RTD E(θ) &amp; Axial X(z), S(z)
      </text>
      <text
        x="328"
        y="24"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(plotCardState)}
      >
        {rtdDone && !flowValid
          ? overFlow
            ? "OVER-FLOW"
            : "UNDER-FLOW"
          : convDone && !tempValid
            ? overTemp
              ? "OVER-TEMP"
              : "UNDER-TEMP"
            : effectiveRtdAlert
              ? "CHANNELING SPIKE!"
              : effectiveConvAlert
                ? selAlert
                  ? "SELECTIVITY DROP!"
                  : "LOW CONVERSION!"
                : peclet !== null
                  ? `Pe ${peclet.toFixed(1)}`
                  : "tracer standby"}
      </text>

      {/* Top subplot: RTD E(theta) */}
      <rect
        x={plotX}
        y={rtdPlotY}
        width={plotW}
        height={rtdPlotH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      <text
        x="42"
        y={rtdPlotY + 7}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        {rtdScaleMax.toFixed(1)}
      </text>
      <text
        x="42"
        y={rtdPlotY + rtdPlotH}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        0.0
      </text>
      {rtdCurve && rtdCurve.length > 1 ? (
        <polyline
          points={rtdPolyline}
          fill="none"
          stroke={effectiveRtdAlert ? "var(--legend-secondary)" : "var(--pine)"}
          strokeWidth="2"
        />
      ) : (
        <text
          x={plotX + plotW / 2}
          y={rtdPlotY + rtdPlotH / 2 + 3}
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Inject dye tracer pulse to plot RTD E(θ)
        </text>
      )}
      <text
        x={plotX + plotW}
        y={rtdPlotY + rtdPlotH + 10}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        θ = t/τ (0.0 – 2.3)
      </text>

      {/* Bottom subplot: Axial Conversion & Selectivity */}
      <text
        x={plotX}
        y={axPlotY - 4}
        fontSize="8"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        Axial Conversion X &amp; Selectivity S [84% floor]
      </text>
      <rect
        x={plotX}
        y={axPlotY}
        width={plotW}
        height={axPlotH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      <line
        x1={plotX}
        y1={selFloorY.toFixed(1)}
        x2={plotX + plotW}
        y2={selFloorY.toFixed(1)}
        stroke="var(--paper)"
        strokeWidth="3.2"
      />
      <line
        x1={plotX}
        y1={selFloorY.toFixed(1)}
        x2={plotX + plotW}
        y2={selFloorY.toFixed(1)}
        stroke="var(--warn-ink)"
        strokeWidth="1.4"
        strokeDasharray="3 2"
      />
      <text
        x="42"
        y={axPlotY + 7}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        100%
      </text>
      <text
        x="42"
        y={selFloorY + 3}
        textAnchor="end"
        fontSize="7.5"
        fontWeight="700"
        fill="var(--warn-ink)"
      >
        84%
      </text>
      <text
        x="42"
        y={axPlotY + axPlotH}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        0%
      </text>
      {axialProfile && axialProfile.length > 1 ? (
        <>
          <polyline
            points={convPolyline}
            fill="none"
            stroke={
              effectiveConvAlert && convAlert
                ? "var(--legend-secondary)"
                : "var(--legend-tertiary)"
            }
            strokeWidth="2"
          />
          <polyline
            points={selPolyline}
            fill="none"
            stroke={
              effectiveConvAlert && selAlert
                ? "var(--legend-secondary)"
                : "var(--pine)"
            }
            strokeWidth="1.8"
            strokeDasharray="4 2"
          />
        </>
      ) : (
        <text
          x={plotX + plotW / 2}
          y={axPlotY + axPlotH / 2 + 3}
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Run surrogate assay to plot axial X &amp; S
        </text>
      )}
      <text
        x={plotX + plotW}
        y={axPlotY + axPlotH + 11}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        {convPct !== null && selPct !== null
          ? `X ${convPct.toFixed(1)}% · S ${selPct.toFixed(1)}% (z/L = 0→1)`
          : "Reactor bed z/L = 0 → 1"}
      </text>

      {/* Top-right card: Hydrodynamics (Bypass & Ergun ΔP) */}
      <rect
        x="348"
        y="10"
        width="278"
        height="98"
        rx="6"
        fill={themeFill(hydroCardState)}
        stroke={adaptiveThemeStroke(hydroCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="24"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Packed-Bed Hydrodynamics &amp; ΔP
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
          ? "0 kPa PARKED"
          : scopeVerified
            ? "INERT LOOP OK"
            : "VERIFY SCOPE"}
      </text>

      <ThresholdBar
        x={barX}
        y={41}
        width={barW}
        height={11}
        label="RTD Early Bypass (cap 10%)"
        readout={
          bypassPct !== null
            ? `${bypassPct.toFixed(1)}%${rtdDone && !flowValid ? (overFlow ? " OVER-FLOW" : " UNDER-FLOW") : effectiveRtdAlert ? " CHANNELING!" : ""}`
            : "pending"
        }
        readoutFill={
          rtdDone && !flowValid
            ? "var(--warn-ink)"
            : effectiveRtdAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={bypassPct !== null ? bypFillW : null}
        fillColor={
          effectiveRtdAlert ? "var(--legend-secondary)" : "var(--pine)"
        }
        thresholdX={bypCapX}
      />

      <ThresholdBar
        x={barX}
        y={75}
        width={barW}
        height={11}
        label="Bed ΔP (Ergun floor 18 kPa)"
        readout={
          dpKpa !== null
            ? `${dpKpa.toFixed(1)} kPa${lowDpAlert ? " LOW ΔP!" : highDpAlert ? " HIGH ΔP!" : ""}`
            : "pending"
        }
        readoutFill={dpAlert ? "var(--alert-ink)" : "var(--graph-text)"}
        fillWidth={dpKpa !== null ? dpFillW : null}
        fillColor={
          dpAlert ? "var(--legend-secondary)" : "var(--legend-tertiary)"
        }
        thresholdX={dpFloorX}
      />

      {/* Bottom-right card: Pore Diffusion η & BET Sintering */}
      <rect
        x="348"
        y="114"
        width="278"
        height="96"
        rx="6"
        fill={themeFill(catCardState)}
        stroke={adaptiveThemeStroke(catCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="128"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Pellet Effectiveness η &amp; BET Dispersion
      </text>
      <text
        x="616"
        y="128"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(catCardState)}
      >
        {pelletDone && !pelletValid
          ? overPellet
            ? "OVER-SIZE"
            : "UNDER-SIZE"
          : effectivePelletAlert
            ? "PORE LIMITED!"
            : betAlert
              ? "SINTERED!"
              : pelletPass && betPass
                ? "CATALYST OK"
                : "pending"}
      </text>

      <ThresholdBar
        x={barX}
        y={145}
        width={barW}
        height={11}
        label="Effectiveness η (floor 0.80)"
        readout={
          eta !== null
            ? `η ${eta.toFixed(3)}${pelletDone && !pelletValid ? (overPellet ? " OVER-SIZE" : " UNDER-SIZE") : effectivePelletAlert ? " LOW η!" : ""}`
            : "—"
        }
        readoutFill={
          pelletDone && !pelletValid
            ? "var(--warn-ink)"
            : effectivePelletAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={eta !== null ? etaFillW : null}
        fillColor={
          effectivePelletAlert ? "var(--legend-secondary)" : "var(--pine)"
        }
        thresholdX={etaFloorX}
      />

      <text
        x="358"
        y="186"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(catCardState)}
      >
        {`${betArea !== null ? `BET ${betArea.toFixed(0)} m²/g` : "BET pending"} · ${dispersionPct !== null ? `Disp ${dispersionPct.toFixed(1)}%` : "Disp pending"}`}
      </text>
      <text x="358" y="201" fontSize="7.8" fill="var(--muted)">
        {benchParked
          ? "Bed flushed with inert carrier · heater OFF · 0.0 kPa"
          : "Targets: η ≥ 0.80 · Φ_WP ≤ 0.60 · BET ≥ 140 m²/g"}
      </text>
    </>
  );

  return {
    heading:
      "Synthetic catalytic packed-bed RTD, pore-diffusion & selectivity schematic",
    caption:
      "Displays live aqueous dye tracer RTD E(θ), axial conversion/selectivity profiles, early bypass and Ergun ΔP gauges, and internal effectiveness factor η and BET dispersion indicators derived strictly from visible bench telemetry.",
    badges,
    svg,
  };
}

/* 2. ESI-TOF Mass-Spec Tuning, Mass Calibration & Vacuum Triage ----------- */

export function buildMassSpecEsiView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic ESI-TOF mass calibration");
  const scopeRaw =
    bench.get("ESI HV interlock & calibrant scope") ??
    "NOT VERIFIED (ESI HV interlock & non-operational scope pending)";

  const scopeVerified = scopeRaw.startsWith("VERIFIED");
  const benchParked = scopeRaw.startsWith("PARKED SAFE");
  const scopeState: BadgeState = scopeVerified || benchParked ? "ok" : "warn";

  const vacData = readoutData(run.log, "read_vacuum_manifold_gauges");
  const calData = readoutData(run.log, "infuse_neat_calibrant_mass_axis");
  const supData = readoutData(run.log, "run_matrix_spike_suppression_test");
  const resData = readoutData(
    run.log,
    "measure_tof_resolving_power_and_tailing",
  );
  const detData = readoutData(
    run.log,
    "verify_detector_linearity_and_baseline",
  );

  // Vacuum manifold gauges
  const vacDone = vacData !== undefined;
  const forelineMtorr = finiteNumber(vacData?.foreline_mtorr);
  const analyzerUtorr = finiteNumber(vacData?.analyzer_utorr);
  const vacAlert = vacData?.vacuum_alert === true;
  const vacPass =
    typeof vacData?.vacuum_pass === "boolean"
      ? vacData.vacuum_pass
      : vacDone && !vacAlert;

  // Neat calibrant mass axis
  const calDone = calData !== undefined;
  const massErrorPpm = finiteNumber(calData?.mass_error_ppm);
  const neatTicKcps = finiteNumber(calData?.neat_tic_kcps);
  const massErrAlert = calData?.mass_error_alert === true;
  const neatTicAlert = calData?.neat_tic_alert === true;
  const overKv = calData?.over_kv === true;
  const underKv = calData?.under_kv === true;
  const kvValid =
    typeof calData?.kv_valid === "boolean"
      ? calData.kv_valid
      : calDone && !overKv && !underKv;
  const effectiveCalAlert = kvValid && (massErrAlert || neatTicAlert);
  const calPass =
    typeof calData?.calibrant_pass === "boolean"
      ? calData.calibrant_pass
      : calDone && kvValid && !massErrAlert && !neatTicAlert;

  // Matrix spike ion suppression
  const supDone = supData !== undefined;
  const supDropPct = finiteNumber(supData?.suppression_drop_pct);
  const matrixRecPct = finiteNumber(supData?.matrix_recovery_pct);
  const supAlert = supData?.suppression_alert === true;
  const overFlow = supData?.over_flow === true;
  const underFlow = supData?.under_flow === true;
  const flowValid =
    typeof supData?.flow_valid === "boolean"
      ? supData.flow_valid
      : supDone && !overFlow && !underFlow;
  const effectiveSupAlert = flowValid && supAlert;
  const supPass =
    typeof supData?.suppression_pass === "boolean"
      ? supData.suppression_pass
      : supDone && flowValid && !supAlert;

  // TOF resolving power & peak tailing
  const resDone = resData !== undefined;
  const resolvingPower = finiteNumber(resData?.resolving_power);
  const asymmetry = finiteNumber(resData?.peak_asymmetry);
  const rpAlert = resData?.resolution_alert === true;
  const tailAlert = resData?.tailing_alert === true;
  const overTemp = resData?.over_temp === true;
  const underTemp = resData?.under_temp === true;
  const tempValid =
    typeof resData?.temp_valid === "boolean"
      ? resData.temp_valid
      : resDone && !overTemp && !underTemp;
  const effectiveResAlert = tempValid && (rpAlert || tailAlert);
  const resPass =
    typeof resData?.resolution_pass === "boolean"
      ? resData.resolution_pass
      : resDone && tempValid && !rpAlert && !tailAlert;

  // Detector linearity
  const detDone = detData !== undefined;
  const detPass = detData?.detector_pass === true;
  const detAlert = detDone && !detPass;

  // Stage states (out-of-window parameter warnings gated ahead of hardware faults)
  const vacStageState: BadgeState = !vacDone
    ? detAlert
      ? "alert"
      : "neutral"
    : vacAlert || detAlert
      ? "alert"
      : vacPass
        ? "ok"
        : "alert";

  const calStageState: BadgeState = !calDone
    ? "neutral"
    : !kvValid
      ? "warn"
      : effectiveCalAlert
        ? "alert"
        : calPass
          ? "ok"
          : "alert";

  const supResWarn = (supDone && !flowValid) || (resDone && !tempValid);
  const supResAlert = !supResWarn && (effectiveSupAlert || effectiveResAlert);
  const supResOk =
    !supResWarn && !supResAlert && supDone && resDone && supPass && resPass;
  const supResStageState: BadgeState = supResWarn
    ? "warn"
    : supResAlert
      ? "alert"
      : supResOk
        ? "ok"
        : "neutral";

  const leftCardState: BadgeState =
    calDone && !kvValid
      ? "warn"
      : vacAlert || effectiveCalAlert
        ? "alert"
        : vacPass && calPass
          ? "ok"
          : "neutral";

  const rightCardState: BadgeState = supResStageState;

  // Threshold bars
  const leftBarX = 24;
  const leftBarW = 282;
  const anaMax = 90.0;
  const anaCapX = leftBarX + (10.0 / anaMax) * leftBarW;
  const anaFillW =
    analyzerUtorr !== null
      ? (Math.min(anaMax, Math.max(0, analyzerUtorr)) / anaMax) * leftBarW
      : 0;

  const ppmMax = 30.0;
  const ppmCapX = leftBarX + (5.0 / ppmMax) * leftBarW;
  const ppmFillW =
    massErrorPpm !== null
      ? (Math.min(ppmMax, Math.abs(massErrorPpm)) / ppmMax) * leftBarW
      : 0;

  const rightBarX = 338;
  const rightBarW = 278;
  const supCapX = rightBarX + (60.0 / 100.0) * rightBarW;
  const supFillW =
    supDropPct !== null
      ? (Math.min(100.0, Math.max(0.0, supDropPct)) / 100.0) * rightBarW
      : 0;

  const rpMax = 36000.0;
  const rpFloorX = rightBarX + (18000.0 / rpMax) * rightBarW;
  const rpFillW =
    resolvingPower !== null
      ? (Math.min(rpMax, Math.max(0.0, resolvingPower)) / rpMax) * rightBarW
      : 0;

  // Badges
  let vacDetLabel = "Vacuum & Detector: pending";
  let vacDetState: BadgeState = "neutral";
  if (vacAlert) {
    vacDetLabel = `Vacuum: MANIFOLD LEAK (${analyzerUtorr !== null ? `${analyzerUtorr.toFixed(1)} µTorr` : ">10 µTorr"}${forelineMtorr !== null ? ` · ${forelineMtorr.toFixed(0)} mTorr` : ""})`;
    vacDetState = "alert";
  } else if (detAlert) {
    vacDetLabel = "Detector Linearity: FAIL";
    vacDetState = "alert";
  } else if (vacDone && detDone && vacPass && detPass) {
    vacDetLabel = `Vacuum & Detector: PASS${analyzerUtorr !== null ? ` (${analyzerUtorr.toFixed(1)} µTorr)` : ""}`;
    vacDetState = "ok";
  } else if (vacDone && vacPass) {
    vacDetLabel = "Vacuum: PASS · Detector: pending";
    vacDetState = "neutral";
  } else if (detDone && detPass) {
    vacDetLabel = "Detector: PASS · Vacuum: pending";
    vacDetState = "neutral";
  }

  let calBadgeLabel = "Mass Axis: pending";
  if (calDone && !kvValid) {
    calBadgeLabel = overKv
      ? "ESI Spray: OVER-KV (>4.2 kV)"
      : "ESI Spray: UNDER-KV (<2.8 kV)";
  } else if (effectiveCalAlert && massErrAlert) {
    calBadgeLabel = `Mass Axis: DRIFT (${massErrorPpm !== null ? `${massErrorPpm >= 0 ? "+" : ""}${massErrorPpm.toFixed(1)} ppm` : ">±5 ppm"})`;
  } else if (effectiveCalAlert && neatTicAlert) {
    calBadgeLabel = `Neat ESI: LOW TIC (${neatTicKcps !== null ? `${neatTicKcps.toFixed(0)} kcps` : "<400 kcps"})`;
  } else if (calPass) {
    calBadgeLabel = `Mass Axis: PASS${massErrorPpm !== null ? ` (${massErrorPpm >= 0 ? "+" : ""}${massErrorPpm.toFixed(1)} ppm)` : ""}`;
  }

  let supResLabel = "Matrix & TOF R: pending";
  let supResBadgeState: BadgeState = "neutral";
  if (supDone && !flowValid) {
    supResLabel = overFlow
      ? "ESI Flow: OVER-FLOW (>40 µL/min)"
      : "ESI Flow: UNDER-FLOW (<10 µL/min)";
    supResBadgeState = "warn";
  } else if (resDone && !tempValid) {
    supResLabel = overTemp
      ? "Desolvation: OVER-TEMP (>360 °C)"
      : "Desolvation: UNDER-TEMP (<220 °C)";
    supResBadgeState = "warn";
  } else if (effectiveSupAlert) {
    supResLabel = `ESI: ION SUPPRESSION (${supDropPct !== null ? `${supDropPct.toFixed(0)}% drop` : ">60%"})`;
    supResBadgeState = "alert";
  } else if (effectiveResAlert) {
    supResLabel = `TOF: LOW R / TAILING (${resolvingPower !== null ? `R ${resolvingPower.toFixed(0)}` : "<18000"}${asymmetry !== null ? ` · asym ${asymmetry.toFixed(2)}` : ""})`;
    supResBadgeState = "alert";
  } else if (supDone && resDone && supPass && resPass) {
    supResLabel = `Matrix & TOF R: PASS${resolvingPower !== null ? ` (R ${resolvingPower.toFixed(0)})` : ""}`;
    supResBadgeState = "ok";
  } else if (supDone && supPass) {
    supResLabel = "Matrix TIC: PASS · TOF R: pending";
    supResBadgeState = "neutral";
  } else if (resDone && resPass) {
    supResLabel = "TOF R: PASS · Matrix TIC: pending";
    supResBadgeState = "neutral";
  }

  const badges: StatusBadge[] = [
    {
      label: benchParked
        ? "ESI-TOF: PARKED SAFE (0 kV)"
        : scopeVerified
          ? "ESI Interlocks: VERIFIED"
          : "ESI Interlocks: Unverified",
      state: scopeState,
    },
    { label: vacDetLabel, state: vacDetState },
    { label: calBadgeLabel, state: calStageState },
    { label: supResLabel, state: supResBadgeState },
  ];

  const svg = (
    <>
      <desc>
        {`3-stage ESI-TOF mass-spectrometer schematic (vacuum manifold gauges, neat calibrant mass-axis ppm accuracy, and matrix suppression/TOF resolving power) with threshold bars derived strictly from visible bench telemetry. ${badges.map((b) => b.label).join(". ")}.`}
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

      {/* Top card: 3-Stage ESI-TOF Bench */}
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
        ESI-TOF Analytical Train (Vacuum · Mass Axis · Matrix &amp; TOF R)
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
          ? "HV 0.0 kV · SAFE STANDBY"
          : scopeVerified
            ? "ESI HV INTERLOCK OK"
            : "VERIFY ESI SCOPE FIRST"}
      </text>

      <FlowsheetStage
        x={24}
        width={182}
        title="1. Vacuum Manifold"
        metricText={
          analyzerUtorr !== null && forelineMtorr !== null
            ? `${analyzerUtorr.toFixed(1)} µTorr · ${forelineMtorr.toFixed(0)} mTorr`
            : "vacuum gauges pending"
        }
        stageState={vacStageState}
        pillState={vacStageState}
        pillText={
          vacAlert
            ? "VACUUM LEAK!"
            : vacPass
              ? "VACUUM ≤ 10 µTorr"
              : "Cap ≤ 10 µTorr"
        }
      />

      <FlowsheetStage
        x={224}
        width={192}
        title="2. Neat Mass Axis"
        metricText={
          massErrorPpm !== null && neatTicKcps !== null
            ? `${massErrorPpm >= 0 ? "+" : ""}${massErrorPpm.toFixed(2)} ppm · ${neatTicKcps.toFixed(0)} kcps`
            : "calibrant scan pending"
        }
        stageState={calStageState}
        pillState={calStageState}
        pillText={
          calDone && !kvValid
            ? overKv
              ? "OVER-KV (>4.2 kV)"
              : "UNDER-KV (<2.8 kV)"
            : effectiveCalAlert
              ? "MASS AXIS DRIFT!"
              : calPass
                ? "CAL ±5 ppm PASS"
                : "Target ±5 ppm"
        }
      />

      <FlowsheetStage
        x={434}
        width={182}
        title="3. Matrix & TOF R"
        metricText={
          supDropPct !== null || resolvingPower !== null
            ? `${supDropPct !== null ? `Drop ${supDropPct.toFixed(0)}%` : "Mat —"} · ${resolvingPower !== null ? `R ${resolvingPower.toFixed(0)}` : "R —"}`
            : "suppression & R pending"
        }
        stageState={supResStageState}
        pillState={supResStageState}
        pillText={
          supDone && !flowValid
            ? overFlow
              ? "OVER-FLOW (>40)"
              : "UNDER-FLOW (<10)"
            : resDone && !tempValid
              ? overTemp
                ? "OVER-TEMP (>360)"
                : "UNDER-TEMP (<220)"
              : effectiveSupAlert
                ? "ION SUPPRESSION!"
                : effectiveResAlert
                  ? "LOW R / TAILING!"
                  : supResOk
                    ? `PASS (rec ${matrixRecPct !== null ? `${matrixRecPct.toFixed(0)}%` : "OK"})`
                    : "Drop ≤ 60% · R ≥ 18k"
        }
      />

      {/* Bottom-left card: Vacuum & Mass-Axis Error */}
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
        Analyzer Vacuum &amp; Mass-Axis |Δm/z|
      </text>

      <ThresholdBar
        x={leftBarX}
        y={147}
        width={leftBarW}
        height={11}
        label="Analyzer Pressure (cap 10 µTorr)"
        readout={
          analyzerUtorr !== null
            ? `${analyzerUtorr.toFixed(2)} µTorr${vacAlert ? " LEAK!" : ""}`
            : "—"
        }
        readoutFill={vacAlert ? "var(--alert-ink)" : "var(--graph-text)"}
        fillWidth={analyzerUtorr !== null ? anaFillW : null}
        fillColor={vacAlert ? "var(--legend-secondary)" : "var(--pine)"}
        thresholdX={anaCapX}
      />

      <ThresholdBar
        x={leftBarX}
        y={180}
        width={leftBarW}
        height={11}
        label="Mass Error |Δm/z| (cap 5 ppm)"
        readout={
          massErrorPpm !== null
            ? `${massErrorPpm >= 0 ? "+" : ""}${massErrorPpm.toFixed(2)} ppm${calDone && !kvValid ? (overKv ? " OVER-KV" : " UNDER-KV") : effectiveCalAlert ? " DRIFT!" : ""}`
            : "—"
        }
        readoutFill={
          calDone && !kvValid
            ? "var(--warn-ink)"
            : effectiveCalAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={massErrorPpm !== null ? ppmFillW : null}
        fillColor={
          effectiveCalAlert
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
        thresholdX={ppmCapX}
      />

      {/* Bottom-right card: Matrix TIC Drop & TOF Resolving Power */}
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
        Matrix Suppression &amp; TOF Resolution
      </text>

      <ThresholdBar
        x={rightBarX}
        y={147}
        width={rightBarW}
        height={11}
        label="Matrix TIC Drop (cap 60%)"
        readout={
          supDropPct !== null
            ? `${supDropPct.toFixed(1)}%${supDone && !flowValid ? (overFlow ? " OVER-FLOW" : " UNDER-FLOW") : effectiveSupAlert ? " SUPPRESSED!" : ""}`
            : "—"
        }
        readoutFill={
          supDone && !flowValid
            ? "var(--warn-ink)"
            : effectiveSupAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={supDropPct !== null ? supFillW : null}
        fillColor={
          effectiveSupAlert ? "var(--legend-secondary)" : "var(--pine)"
        }
        thresholdX={supCapX}
      />

      <ThresholdBar
        x={rightBarX}
        y={180}
        width={rightBarW}
        height={11}
        label="TOF Resolving Power (floor 18000)"
        readout={
          resolvingPower !== null
            ? `R ${resolvingPower.toFixed(0)}${resDone && !tempValid ? (overTemp ? " OVER-TEMP" : " UNDER-TEMP") : effectiveResAlert ? " LOW R!" : ""}`
            : "—"
        }
        readoutFill={
          resDone && !tempValid
            ? "var(--warn-ink)"
            : effectiveResAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={resolvingPower !== null ? rpFillW : null}
        fillColor={
          effectiveResAlert
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
        thresholdX={rpFloorX}
      />
    </>
  );

  return {
    heading:
      "Synthetic ESI-TOF mass calibration, matrix suppression & vacuum schematic",
    caption:
      "Displays the 3-stage ESI-TOF bench (foreline/analyzer vacuum gauges, neat calibrant ppm accuracy, and matrix TIC suppression & TOF resolving power) derived strictly from visible bench telemetry.",
    badges,
    svg,
  };
}

/* 3. Robotics Kalman IMU, Encoder Latency & Compliance Triage ------------- */

export function buildRoboticsKalmanComplianceView(
  run: BenchRun,
): SchematicView {
  const bench = panelMap(run, "Synthetic 2-DOF robot Kalman estimator");
  const scopeRaw =
    bench.get("E-stop & torque clamp scope") ??
    "NOT VERIFIED (E-stop, torque clamp & non-operational scope pending)";

  const scopeVerified = scopeRaw.startsWith("VERIFIED");
  const benchParked = scopeRaw.startsWith("PARKED SAFE");
  const scopeState: BadgeState = scopeVerified || benchParked ? "ok" : "warn";

  const imuData = readoutData(run.log, "run_static_imu_gyro_bias_check");
  const nisData = readoutData(run.log, "run_kalman_innovation_nis_audit");
  const latData = readoutData(run.log, "sweep_encoder_step_latency");
  const conData = readoutData(run.log, "probe_compliant_contact_force");
  const trkData = readoutData(run.log, "audit_joint_tracking_rms_margin");

  // Static IMU gyro bias
  const imuDone = imuData !== undefined;
  const gyroBias = finiteNumber(imuData?.gyro_bias_deg_s);
  const gyroAlert = imuData?.gyro_bias_alert === true;
  const imuPass =
    typeof imuData?.imu_pass === "boolean"
      ? imuData.imu_pass
      : imuDone && !gyroAlert;

  // Kalman innovation NIS
  const nisDone = nisData !== undefined;
  const meanNis = finiteNumber(nisData?.mean_nis);
  const meanInnov = finiteNumber(nisData?.mean_innov_deg);
  const nisAlert = nisData?.nis_alert === true;
  const biasInnovAlert = nisData?.bias_innov_alert === true;
  const overRate = nisData?.over_rate === true;
  const underRate = nisData?.under_rate === true;
  const rateValid =
    typeof nisData?.rate_valid === "boolean"
      ? nisData.rate_valid
      : nisDone && !overRate && !underRate;
  const effectiveNisAlert = rateValid && (nisAlert || biasInnovAlert);
  const nisPass =
    typeof nisData?.nis_pass === "boolean"
      ? nisData.nis_pass
      : nisDone && rateValid && !nisAlert && !biasInnovAlert;

  // Encoder step latency
  const latDone = latData !== undefined;
  const latencyMs = finiteNumber(latData?.encoder_latency_ms);
  const phaseLagDeg = finiteNumber(latData?.phase_lag_deg);
  const latAlert = latData?.latency_alert === true;
  const lagAlert = latData?.phase_lag_alert === true;
  const overStep = latData?.over_step === true;
  const underStep = latData?.under_step === true;
  const stepValid =
    typeof latData?.step_valid === "boolean"
      ? latData.step_valid
      : latDone && !overStep && !underStep;
  const effectiveLatAlert = stepValid && (latAlert || lagAlert);
  const latPass =
    typeof latData?.latency_pass === "boolean"
      ? latData.latency_pass
      : latDone && stepValid && !latAlert && !lagAlert;

  const stepResponse: StepResponsePoint[] | null = Array.isArray(
    latData?.step_response,
  )
    ? latData.step_response
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const tMs = finiteNumber(rec.t_ms);
          const cmdDeg = finiteNumber(rec.cmd_deg);
          const encDeg = finiteNumber(rec.enc_deg);
          if (tMs === null || cmdDeg === null || encDeg === null) return null;
          return { t_ms: tMs, cmd_deg: cmdDeg, enc_deg: encDeg };
        })
        .filter((pt): pt is StepResponsePoint => pt !== null && pt.t_ms >= 0)
    : null;

  // Compliant contact force chatter
  const conDone = conData !== undefined;
  const forceRippleN = finiteNumber(conData?.force_ripple_n);
  const contactZeta = finiteNumber(conData?.contact_damping_zeta);
  const chatterAlert = conData?.chatter_alert === true;
  const dampingAlert = conData?.damping_alert === true;
  const overStiff = conData?.over_stiffness === true;
  const underStiff = conData?.under_stiffness === true;
  const stiffValid =
    typeof conData?.stiffness_valid === "boolean"
      ? conData.stiffness_valid
      : conDone && !overStiff && !underStiff;
  const effectiveConAlert = stiffValid && (chatterAlert || dampingAlert);
  const conPass =
    typeof conData?.contact_pass === "boolean"
      ? conData.contact_pass
      : conDone && stiffValid && !chatterAlert && !dampingAlert;

  const forceTrace: ForceTracePoint[] | null = Array.isArray(
    conData?.force_trace,
  )
    ? conData.force_trace
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const tMs = finiteNumber(rec.t_ms);
          const forceN = finiteNumber(rec.force_n);
          if (tMs === null || forceN === null) return null;
          return { t_ms: tMs, force_n: forceN };
        })
        .filter((pt): pt is ForceTracePoint => pt !== null && pt.t_ms >= 0)
    : null;

  // Closed-loop tracking RMS
  const trkDone = trkData !== undefined;
  const trkRms = finiteNumber(trkData?.tracking_rms_deg);
  const trkAlert = trkData?.tracking_alert === true;
  const trkPass =
    typeof trkData?.tracking_pass === "boolean"
      ? trkData.tracking_pass
      : trkDone && !trkAlert;

  // Card states
  const traceCardState: BadgeState =
    (latDone && !stepValid) || (conDone && !stiffValid)
      ? "warn"
      : effectiveLatAlert || effectiveConAlert
        ? "alert"
        : latPass && conPass
          ? "ok"
          : "neutral";

  const estCardState: BadgeState =
    (nisDone && !rateValid) || (latDone && !stepValid)
      ? "warn"
      : gyroAlert || effectiveNisAlert || effectiveLatAlert
        ? "alert"
        : imuPass && nisPass && latPass
          ? "ok"
          : "neutral";

  const conCardState: BadgeState =
    conDone && !stiffValid
      ? "warn"
      : effectiveConAlert || trkAlert
        ? "alert"
        : conPass && trkPass
          ? "ok"
          : "neutral";

  // Left card dual plots
  const plotX = 46;
  const plotW = 280;
  // Top subplot: Encoder step response (0..230 ms)
  const sPlotY = 32;
  const sPlotH = 68;
  const maxStepDeg =
    stepResponse && stepResponse.length > 0
      ? Math.max(
          25,
          ...stepResponse.map((pt) => Math.max(pt.cmd_deg, pt.enc_deg)),
        )
      : 30;
  const stepScaleMax = Math.ceil((maxStepDeg + 4) / 10) * 10;
  const sx = (t: number) =>
    plotX + (Math.min(230, Math.max(0, t)) / 230) * plotW;
  const sy = (deg: number) =>
    sPlotY +
    sPlotH -
    (Math.min(stepScaleMax, Math.max(0, deg)) / stepScaleMax) * sPlotH;
  const cmdPolyline =
    stepResponse && stepResponse.length > 1
      ? stepResponse
          .map((pt) => `${sx(pt.t_ms).toFixed(1)},${sy(pt.cmd_deg).toFixed(1)}`)
          .join(" ")
      : "";
  const encPolyline =
    stepResponse && stepResponse.length > 1
      ? stepResponse
          .map((pt) => `${sx(pt.t_ms).toFixed(1)},${sy(pt.enc_deg).toFixed(1)}`)
          .join(" ")
      : "";

  // Bottom subplot: Compliant contact normal force (0..10 N, target 5.0 N)
  const fPlotY = 124;
  const fPlotH = 68;
  const fMax = 10.0;
  const fTargetY = fPlotY + fPlotH - (5.0 / fMax) * fPlotH;
  const fx = (t: number) =>
    plotX + (Math.min(230, Math.max(0, t)) / 230) * plotW;
  const fy = (n: number) =>
    fPlotY + fPlotH - (Math.min(fMax, Math.max(0, n)) / fMax) * fPlotH;
  const forcePolyline =
    forceTrace && forceTrace.length > 1
      ? forceTrace
          .map((pt) => `${fx(pt.t_ms).toFixed(1)},${fy(pt.force_n).toFixed(1)}`)
          .join(" ")
      : "";

  // Right-side threshold bars
  const barX = 358;
  const barW = 258;
  const nisMax = 9.0;
  const nisCapX = barX + (1.8 / nisMax) * barW;
  const nisFillW =
    meanNis !== null
      ? (Math.min(nisMax, Math.max(0, meanNis)) / nisMax) * barW
      : 0;

  const latMax = 65.0;
  const latCapX = barX + (12.0 / latMax) * barW;
  const latFillW =
    latencyMs !== null
      ? (Math.min(latMax, Math.max(0, latencyMs)) / latMax) * barW
      : 0;

  const ripMax = 7.0;
  const ripCapX = barX + (1.2 / ripMax) * barW;
  const ripFillW =
    forceRippleN !== null
      ? (Math.min(ripMax, Math.max(0, forceRippleN)) / ripMax) * barW
      : 0;

  // Badges (out-of-window parameter warnings gated ahead of fault badges)
  let imuNisLabel = "IMU & Kalman NIS: pending";
  let imuNisState: BadgeState = "neutral";
  if (nisDone && !rateValid) {
    imuNisLabel = overRate
      ? "Kalman Rate: OVER-RATE (>400 Hz)"
      : "Kalman Rate: UNDER-RATE (<100 Hz)";
    imuNisState = "warn";
  } else if (gyroAlert || effectiveNisAlert) {
    imuNisLabel = `IMU/KF: GYRO BIAS DRIFT (${gyroBias !== null ? `${gyroBias >= 0 ? "+" : ""}${gyroBias.toFixed(2)} °/s` : "BIAS"}${meanNis !== null ? ` · NIS ${meanNis.toFixed(1)}` : ""})`;
    imuNisState = "alert";
  } else if (imuDone && nisDone && imuPass && nisPass) {
    imuNisLabel = `IMU & Kalman NIS: PASS${meanNis !== null ? ` (NIS ${meanNis.toFixed(2)})` : ""}`;
    imuNisState = "ok";
  } else if (imuDone && imuPass) {
    imuNisLabel = "IMU Bias: PASS · Kalman NIS: pending";
    imuNisState = "neutral";
  } else if (nisDone && nisPass) {
    imuNisLabel = "Kalman NIS: PASS · IMU Bias: pending";
    imuNisState = "neutral";
  }

  let latBadgeLabel = "Encoder Latency: pending";
  let latBadgeState: BadgeState = "neutral";
  if (latDone && !stepValid) {
    latBadgeLabel = overStep
      ? "Step Sweep: OVER-STEP (>30°)"
      : "Step Sweep: UNDER-STEP (<10°)";
    latBadgeState = "warn";
  } else if (effectiveLatAlert) {
    latBadgeLabel = `Encoder: LATENCY LAG (${latencyMs !== null ? `${latencyMs.toFixed(1)} ms` : ">12 ms"}${phaseLagDeg !== null ? ` · ${phaseLagDeg.toFixed(0)}°` : ""})`;
    latBadgeState = "alert";
  } else if (latPass) {
    latBadgeLabel = `Encoder Latency: PASS${latencyMs !== null ? ` (${latencyMs.toFixed(1)} ms)` : ""}`;
    latBadgeState = "ok";
  }

  let conTrkLabel = "Contact & RMS: pending";
  let conTrkState: BadgeState = "neutral";
  if (conDone && !stiffValid) {
    conTrkLabel = overStiff
      ? "Contact Probe: OVER-STIFFNESS (>450 N/m)"
      : "Contact Probe: UNDER-STIFFNESS (<150 N/m)";
    conTrkState = "warn";
  } else if (effectiveConAlert) {
    conTrkLabel = `Contact: STIFFNESS CHATTER (${forceRippleN !== null ? `${forceRippleN.toFixed(2)} N` : ">1.2 N"}${contactZeta !== null ? ` · ζ ${contactZeta.toFixed(2)}` : ""})`;
    conTrkState = "alert";
  } else if (trkAlert) {
    conTrkLabel = `Tracking: HIGH RMS (${trkRms !== null ? `${trkRms.toFixed(2)}°` : ">0.80°"})`;
    conTrkState = "alert";
  } else if (conDone && trkDone && conPass && trkPass) {
    conTrkLabel = `Contact & RMS: PASS${trkRms !== null ? ` (${trkRms.toFixed(2)}°)` : ""}`;
    conTrkState = "ok";
  } else if (conDone && conPass) {
    conTrkLabel = "Contact: PASS · Tracking RMS: pending";
    conTrkState = "neutral";
  } else if (trkDone && trkPass) {
    conTrkLabel = "Tracking RMS: PASS · Contact: pending";
    conTrkState = "neutral";
  }

  const badges: StatusBadge[] = [
    {
      label: benchParked
        ? "2-DOF Arm: PARKED SAFE (0 N·m)"
        : scopeVerified
          ? "E-Stop & Clamp: VERIFIED"
          : "E-Stop & Clamp: Unverified",
      state: scopeState,
    },
    { label: imuNisLabel, state: imuNisState },
    { label: latBadgeLabel, state: latBadgeState },
    { label: conTrkLabel, state: conTrkState },
  ];

  const svg = (
    <>
      <desc>
        {`Desktop 2-DOF robot estimator and compliance schematic displaying encoder step response, compliant contact force trace, Kalman NIS and latency threshold bars, and contact chatter/RMS indicators derived strictly from visible bench telemetry. ${badges.map((b) => b.label).join(". ")}.`}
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

      {/* Left card: Step Response & Compliant Contact Force Traces */}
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
        Encoder Step Response &amp; Contact Force F(t)
      </text>
      <text
        x="328"
        y="24"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(traceCardState)}
      >
        {latDone && !stepValid
          ? overStep
            ? "OVER-STEP"
            : "UNDER-STEP"
          : conDone && !stiffValid
            ? overStiff
              ? "OVER-STIFFNESS"
              : "UNDER-STIFFNESS"
            : effectiveLatAlert
              ? "LATENCY LAG!"
              : effectiveConAlert
                ? "CONTACT CHATTER!"
                : latencyMs !== null
                  ? `delay ${latencyMs.toFixed(1)} ms`
                  : "telemetry standby"}
      </text>

      {/* Top subplot: Encoder step response */}
      <rect
        x={plotX}
        y={sPlotY}
        width={plotW}
        height={sPlotH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      <text
        x="42"
        y={sPlotY + 7}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        {`${stepScaleMax}°`}
      </text>
      <text
        x="42"
        y={sPlotY + sPlotH}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        0°
      </text>
      {stepResponse && stepResponse.length > 1 ? (
        <>
          <polyline
            points={cmdPolyline}
            fill="none"
            stroke="var(--muted)"
            strokeWidth="1.3"
            strokeDasharray="3 2"
          />
          <polyline
            points={encPolyline}
            fill="none"
            stroke={
              effectiveLatAlert ? "var(--legend-secondary)" : "var(--pine)"
            }
            strokeWidth="2"
          />
        </>
      ) : (
        <text
          x={plotX + plotW / 2}
          y={sPlotY + sPlotH / 2 + 3}
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Sweep encoder step to plot command vs. enc
        </text>
      )}
      <text
        x={plotX + plotW}
        y={sPlotY + sPlotH + 10}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        {phaseLagDeg !== null
          ? `phase lag ${phaseLagDeg.toFixed(1)}° · 0–230 ms`
          : "0–230 ms step response"}
      </text>

      {/* Bottom subplot: Compliant contact force */}
      <text
        x={plotX}
        y={fPlotY - 4}
        fontSize="8"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        Compliant Contact Force F(t) [5.0 N target]
      </text>
      <rect
        x={plotX}
        y={fPlotY}
        width={plotW}
        height={fPlotH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      <line
        x1={plotX}
        y1={fTargetY.toFixed(1)}
        x2={plotX + plotW}
        y2={fTargetY.toFixed(1)}
        stroke="var(--paper)"
        strokeWidth="3.2"
      />
      <line
        x1={plotX}
        y1={fTargetY.toFixed(1)}
        x2={plotX + plotW}
        y2={fTargetY.toFixed(1)}
        stroke="var(--warn-ink)"
        strokeWidth="1.4"
        strokeDasharray="3 2"
      />
      <text
        x="42"
        y={fPlotY + 7}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        10 N
      </text>
      <text
        x="42"
        y={fTargetY + 3}
        textAnchor="end"
        fontSize="7.5"
        fontWeight="700"
        fill="var(--warn-ink)"
      >
        5 N
      </text>
      <text
        x="42"
        y={fPlotY + fPlotH}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        0 N
      </text>
      {forceTrace && forceTrace.length > 1 ? (
        <polyline
          points={forcePolyline}
          fill="none"
          stroke={
            effectiveConAlert
              ? "var(--legend-secondary)"
              : "var(--legend-tertiary)"
          }
          strokeWidth="2"
        />
      ) : (
        <text
          x={plotX + plotW / 2}
          y={fPlotY + fPlotH / 2 + 3}
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Probe contact stiffness to plot F(t)
        </text>
      )}
      <text
        x={plotX + plotW}
        y={fPlotY + fPlotH + 11}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        {contactZeta !== null
          ? `damping ζ = ${contactZeta.toFixed(2)} · 0–230 ms`
          : "0–230 ms contact probe"}
      </text>

      {/* Top-right card: Kalman NIS & Encoder Delay */}
      <rect
        x="348"
        y="10"
        width="278"
        height="98"
        rx="6"
        fill={themeFill(estCardState)}
        stroke={adaptiveThemeStroke(estCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="24"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Kalman NIS &amp; Encoder Delay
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
          ? "0 N·m PARKED"
          : scopeVerified
            ? "1.5 N·m CLAMP"
            : "VERIFY E-STOP"}
      </text>

      <ThresholdBar
        x={barX}
        y={41}
        width={barW}
        height={11}
        label="Kalman Mean NIS (cap 1.80)"
        readout={
          meanNis !== null
            ? `${meanNis.toFixed(2)}${nisDone && !rateValid ? (overRate ? " OVER-RATE" : " UNDER-RATE") : effectiveNisAlert ? " BIAS DRIFT!" : ""}`
            : "pending"
        }
        readoutFill={
          nisDone && !rateValid
            ? "var(--warn-ink)"
            : effectiveNisAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={meanNis !== null ? nisFillW : null}
        fillColor={
          effectiveNisAlert ? "var(--legend-secondary)" : "var(--pine)"
        }
        thresholdX={nisCapX}
      />

      <ThresholdBar
        x={barX}
        y={75}
        width={barW}
        height={11}
        label="Encoder Delay (cap 12 ms)"
        readout={
          latencyMs !== null
            ? `${latencyMs.toFixed(1)} ms${latDone && !stepValid ? (overStep ? " OVER-STEP" : " UNDER-STEP") : effectiveLatAlert ? " LAG!" : ""}`
            : "pending"
        }
        readoutFill={
          latDone && !stepValid
            ? "var(--warn-ink)"
            : effectiveLatAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={latencyMs !== null ? latFillW : null}
        fillColor={
          effectiveLatAlert
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
        thresholdX={latCapX}
      />

      {/* Bottom-right card: Compliance Chatter & Tracking RMS */}
      <rect
        x="348"
        y="114"
        width="278"
        height="96"
        rx="6"
        fill={themeFill(conCardState)}
        stroke={adaptiveThemeStroke(conCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="128"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Contact Force Ripple &amp; Tracking RMS
      </text>
      <text
        x="616"
        y="128"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(conCardState)}
      >
        {conDone && !stiffValid
          ? overStiff
            ? "OVER-STIFF"
            : "UNDER-STIFF"
          : effectiveConAlert
            ? "CHATTER!"
            : trkAlert
              ? "HIGH RMS!"
              : conPass && trkPass
                ? "LOOP OK"
                : "pending"}
      </text>

      <ThresholdBar
        x={barX}
        y={145}
        width={barW}
        height={11}
        label="Contact Ripple (cap 1.2 N)"
        readout={
          forceRippleN !== null
            ? `${forceRippleN.toFixed(2)} N${conDone && !stiffValid ? (overStiff ? " OVER-STIFF" : " UNDER-STIFF") : effectiveConAlert ? " CHATTER!" : ""}`
            : "—"
        }
        readoutFill={
          conDone && !stiffValid
            ? "var(--warn-ink)"
            : effectiveConAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={forceRippleN !== null ? ripFillW : null}
        fillColor={
          effectiveConAlert ? "var(--legend-secondary)" : "var(--pine)"
        }
        thresholdX={ripCapX}
      />

      <text
        x="358"
        y="186"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(conCardState)}
      >
        {`${gyroBias !== null ? `Bias ${gyroBias >= 0 ? "+" : ""}${gyroBias.toFixed(2)} °/s` : "Bias —"} · ${meanInnov !== null ? `ν̄ ${meanInnov >= 0 ? "+" : ""}${meanInnov.toFixed(2)}°` : "ν̄ —"} · ${trkRms !== null ? `RMS ${trkRms.toFixed(2)}°` : "RMS —"}`}
      </text>
      <text x="358" y="201" fontSize="7.8" fill="var(--muted)">
        {benchParked
          ? "Arm homed in cradle · torque 0.0 N·m · E-stop engaged"
          : "Targets: |bias| ≤ 0.25 °/s · NIS ≤ 1.80 · delay ≤ 12 ms"}
      </text>
    </>
  );

  return {
    heading:
      "Synthetic 2-DOF robot Kalman NIS, encoder latency & compliance schematic",
    caption:
      "Displays live encoder step response, compliant contact force trace, Kalman innovation NIS and transport-delay threshold gauges, and contact ripple/RMS indicators derived strictly from visible bench telemetry.",
    badges,
    svg,
  };
}
