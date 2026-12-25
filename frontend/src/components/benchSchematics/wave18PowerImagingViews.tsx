import type { BenchRun } from "../../types";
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

type GateWaveformPoint = {
  t_ns: number;
  v_gs_v: number;
  i_sw_a: number;
};

type InductorWaveformPoint = {
  phase_pct: number;
  i_l_a: number;
};

type ThresholdBarProps = {
  x: number;
  y: number;
  width: number;
  height?: number;
  label: string;
  readout: string;
  readoutFill: string;
  fillWidth: number | null;
  fillColor: string;
  thresholdX?: number;
  thresholdHalved?: boolean;
};

function ThresholdBar({
  x,
  y,
  width,
  height = 11,
  label,
  readout,
  readoutFill,
  fillWidth,
  fillColor,
  thresholdX,
  thresholdHalved = false,
}: ThresholdBarProps) {
  const rightX = x + width;
  const barY = y + 5;
  const topY = barY - (thresholdHalved ? 2 : 3);
  const botY = barY + height + (thresholdHalved ? 2 : 3);
  return (
    <>
      <text
        x={x}
        y={y}
        fontSize="8.5"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        {label}
      </text>
      <text
        x={rightX}
        y={y}
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={readoutFill}
      >
        {readout}
      </text>
      <rect
        x={x}
        y={barY}
        width={width}
        height={height}
        rx="3"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1"
      />
      {fillWidth !== null && (
        <rect
          x={x}
          y={barY + 1}
          width={Math.max(3, fillWidth).toFixed(1)}
          height={height - 2}
          rx="2"
          fill={fillColor}
        />
      )}
      {thresholdX !== undefined && (
        <>
          <line
            x1={thresholdX.toFixed(1)}
            y1={topY}
            x2={thresholdX.toFixed(1)}
            y2={botY}
            stroke="var(--paper)"
            strokeWidth="3.2"
          />
          <line
            x1={thresholdX.toFixed(1)}
            y1={topY}
            x2={thresholdX.toFixed(1)}
            y2={botY}
            stroke="var(--warn-ink)"
            strokeWidth="1.6"
            strokeDasharray="2 2"
          />
        </>
      )}
    </>
  );
}

type FlowsheetStageProps = {
  x: number;
  width: number;
  title: string;
  metricText: string;
  stageState: BadgeState;
  pillState: BadgeState;
  pillText: string;
};

function FlowsheetStage({
  x,
  width,
  title,
  metricText,
  stageState,
  pillState,
  pillText,
}: FlowsheetStageProps) {
  const cx = x + width / 2;
  const pillFill =
    pillState === "neutral" ? "var(--paper)" : themeFill(pillState);
  const pillStroke =
    pillState === "neutral"
      ? "var(--graph-border)"
      : adaptiveThemeStroke(pillState);
  return (
    <>
      <rect
        x={x}
        y="34"
        width={width}
        height="68"
        rx="5"
        fill={themeFill(stageState)}
        stroke={adaptiveThemeStroke(stageState)}
        strokeWidth="1.5"
      />
      <text
        x={cx}
        y="49"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {title}
      </text>
      <text
        x={cx}
        y="65"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="600"
        fill={themeInk(stageState)}
      >
        {metricText}
      </text>
      <rect
        x={x + 10}
        y="74"
        width={width - 20}
        height="20"
        rx="3"
        fill={pillFill}
        stroke={pillStroke}
        strokeWidth="1.2"
      />
      <text
        x={cx}
        y="87"
        textAnchor="middle"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(pillState)}
      >
        {pillText}
      </text>
    </>
  );
}

/* 1. Synchronous Buck Converter Gate-Drive, Ripple & Thermal Triage ------- */

export function buildPowerConverterBuckView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic 24 V -> 12 V synchronous buck");
  const boundaryRaw =
    bench.get("Supply isolation & current limit") ??
    "NOT VERIFIED (isolation, current-limit & non-operational scope pending)";

  const isolationVerified = boundaryRaw.startsWith("VERIFIED");
  const benchParked = boundaryRaw.startsWith("PARKED SAFE");
  const boundaryState: BadgeState =
    isolationVerified || benchParked ? "ok" : "warn";

  const contData = readoutData(
    run.log,
    "check_zero_power_continuity_and_bus_discharge",
  );
  const gateData = readoutData(run.log, "capture_gate_drive_deadtime");
  const rippleData = readoutData(run.log, "capture_inductor_ripple");
  const effData = readoutData(run.log, "measure_efficiency_loss_balance");
  const thermalData = readoutData(run.log, "run_ir_thermal_scan");

  // Continuity & bus discharge
  const contDone = contData !== undefined;
  const contPass = contData?.continuity_pass === true;
  const contAlert = contDone && !contPass;

  // No-load gate drive & dead-time
  const gateDone = gateData !== undefined;
  const vGsPeak = finiteNumber(gateData?.v_gs_peak_v);
  const deadtimeNs = finiteNumber(gateData?.deadtime_ns);
  const shootPeakA = finiteNumber(gateData?.shoot_through_peak_a);
  const noLoadPowerW = finiteNumber(gateData?.no_load_power_w);
  const shootSpikeAlert = gateData?.shoot_through_spike_alert === true;
  const noLoadPowerAlert = gateData?.no_load_power_alert === true;
  const vgsOvershootAlert = gateData?.vgs_overshoot_alert === true;
  const overFreq = gateData?.over_freq === true;
  const underFreq = gateData?.under_freq === true;
  const freqValid =
    typeof gateData?.freq_valid === "boolean"
      ? gateData.freq_valid
      : gateDone && !overFreq && !underFreq;
  const effectiveShootAlert =
    shootSpikeAlert || (freqValid && noLoadPowerAlert);
  const gatePass =
    gateDone &&
    freqValid &&
    !shootSpikeAlert &&
    !noLoadPowerAlert &&
    !vgsOvershootAlert;

  const gateWaveform: GateWaveformPoint[] | null = Array.isArray(
    gateData?.gate_waveform,
  )
    ? gateData.gate_waveform
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const tNs = finiteNumber(rec.t_ns);
          const vGs = finiteNumber(rec.v_gs_v);
          const iSw = finiteNumber(rec.i_sw_a);
          if (tNs === null || vGs === null || iSw === null) return null;
          return { t_ns: tNs, v_gs_v: vGs, i_sw_a: iSw };
        })
        .filter((pt): pt is GateWaveformPoint => pt !== null && pt.t_ns >= 0)
    : null;

  // Inductor ripple ΔI_L
  const rippleDone = rippleData !== undefined;
  const deltaIL = finiteNumber(rippleData?.delta_i_l_a);
  const lEffUh = finiteNumber(rippleData?.l_eff_uh);
  const rippleAlert = rippleData?.ripple_alert === true;
  const overLoad = rippleData?.over_load === true;
  const underLoad = rippleData?.under_load === true;
  const loadValid =
    typeof rippleData?.load_valid === "boolean"
      ? rippleData.load_valid
      : rippleDone && !overLoad && !underLoad;
  const effectiveRippleAlert = loadValid && rippleAlert;
  const ripplePass = rippleDone && loadValid && !rippleAlert;

  const inductorWaveform: InductorWaveformPoint[] | null = Array.isArray(
    rippleData?.inductor_waveform,
  )
    ? rippleData.inductor_waveform
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const phasePct = finiteNumber(rec.phase_pct);
          const iLA = finiteNumber(rec.i_l_a);
          if (phasePct === null || iLA === null) return null;
          return { phase_pct: phasePct, i_l_a: iLA };
        })
        .filter(
          (pt): pt is InductorWaveformPoint => pt !== null && pt.phase_pct >= 0,
        )
    : null;

  // Steady-state efficiency & loss balance
  const effDone = effData !== undefined;
  const effPct = finiteNumber(effData?.efficiency_pct);
  const effAlert = effData?.efficiency_alert === true;
  const effPass = effDone && !effAlert;

  // IR thermal junction scan
  const thermalDone = thermalData !== undefined;
  const tJunctionC = finiteNumber(thermalData?.t_junction_c);
  const rThetaCa = finiteNumber(thermalData?.r_theta_ca_c_w);
  const tjAlert = thermalData?.tj_alert === true;
  const rThetaCaAlert = thermalData?.r_theta_ca_alert === true;
  const overSoak = thermalData?.over_soak === true;
  const underSoak = thermalData?.under_soak === true;
  const dwellValid =
    typeof thermalData?.dwell_valid === "boolean"
      ? thermalData.dwell_valid
      : thermalDone && !overSoak && !underSoak;
  const effectiveTjAlert = dwellValid && tjAlert;
  const thermalPass =
    typeof thermalData?.thermal_pass === "boolean"
      ? thermalData.thermal_pass
      : thermalDone && dwellValid && !tjAlert && !rThetaCaAlert;

  // Card states
  const scopeCardState: BadgeState =
    effectiveShootAlert || vgsOvershootAlert || effectiveRippleAlert
      ? "alert"
      : (gateDone && !freqValid) || (rippleDone && !loadValid)
        ? "warn"
        : gatePass && ripplePass
          ? "ok"
          : "neutral";

  const switchRippleCardState: BadgeState =
    effectiveShootAlert || effectiveRippleAlert
      ? "alert"
      : (gateDone && !freqValid) || (rippleDone && !loadValid)
        ? "warn"
        : gatePass && ripplePass
          ? "ok"
          : "neutral";

  const thermalCardState: BadgeState = !thermalDone
    ? effAlert
      ? "alert"
      : "neutral"
    : rThetaCaAlert || effectiveTjAlert || effAlert
      ? "alert"
      : !dwellValid
        ? "warn"
        : !thermalPass
          ? "alert"
          : "ok";

  // Left card dual-trace oscilloscope geometry
  const plotX = 46;
  const plotW = 280;
  // Top subplot: V_GS(t) 0..22 V, y=32..100 (h=68), 15 V cap line
  const vPlotY = 32;
  const vPlotH = 68;
  const vMax = 22.0;
  const tMaxNs = 115.0;
  const vCapY = vPlotY + vPlotH - (15.0 / vMax) * vPlotH;
  const vgx = (t: number) =>
    plotX + (Math.min(tMaxNs, Math.max(0, t)) / tMaxNs) * plotW;
  const vgy = (v: number) =>
    vPlotY + vPlotH - (Math.min(vMax, Math.max(0, v)) / vMax) * vPlotH;
  const gatePolyline =
    gateWaveform && gateWaveform.length > 1
      ? gateWaveform
          .map(
            (pt) => `${vgx(pt.t_ns).toFixed(1)},${vgy(pt.v_gs_v).toFixed(1)}`,
          )
          .join(" ")
      : "";

  // Bottom subplot: I_L(phase) 0..iLMax, y=124..192 (h=68)
  const iPlotY = 124;
  const iPlotH = 68;
  const maxIl =
    inductorWaveform && inductorWaveform.length > 0
      ? Math.max(...inductorWaveform.map((pt) => pt.i_l_a))
      : 0;
  const iLMax = Math.max(10, Math.ceil((maxIl + 2) / 4) * 4);
  const ilx = (ph: number) =>
    plotX + (Math.min(100, Math.max(0, ph)) / 100) * plotW;
  const ily = (curr: number) =>
    iPlotY + iPlotH - (Math.min(iLMax, Math.max(0, curr)) / iLMax) * iPlotH;
  const inductorPolyline =
    inductorWaveform && inductorWaveform.length > 1
      ? inductorWaveform
          .map(
            (pt) =>
              `${ilx(pt.phase_pct).toFixed(1)},${ily(pt.i_l_a).toFixed(1)}`,
          )
          .join(" ")
      : "";

  // Right-side monotonic threshold bars
  const barX = 358;
  const barW = 258;
  const pnlMaxW = 6.5;
  const pnlCapX = barX + (1.5 / pnlMaxW) * barW;
  const pnlFillW =
    noLoadPowerW !== null
      ? (Math.min(pnlMaxW, Math.max(0, noLoadPowerW)) / pnlMaxW) * barW
      : 0;

  const ripMaxA = 14.0;
  const ripCapX = barX + (4.2 / ripMaxA) * barW;
  const ripFillW =
    deltaIL !== null
      ? (Math.min(ripMaxA, Math.max(0, deltaIL)) / ripMaxA) * barW
      : 0;

  const tjMinScale = 20.0;
  const tjMaxScale = 165.0;
  const tjCapX =
    barX + ((105.0 - tjMinScale) / (tjMaxScale - tjMinScale)) * barW;
  const tjFillW =
    tJunctionC !== null
      ? (Math.min(
          tjMaxScale - tjMinScale,
          Math.max(0, tJunctionC - tjMinScale),
        ) /
          (tjMaxScale - tjMinScale)) *
        barW
      : 0;

  // Status badges (require ALL constituent checks before combined PASS)
  let contGateLabel = "Continuity & Gate Drive: pending";
  let contGateState: BadgeState = "neutral";
  if (contAlert) {
    contGateLabel = "Continuity & Discharge: FAIL";
    contGateState = "alert";
  } else if (effectiveShootAlert) {
    contGateLabel = `Gate/PWM: SHOOT-THROUGH (${shootPeakA !== null ? `${shootPeakA.toFixed(1)} A` : ">3.5 A"}${deadtimeNs !== null ? ` · ${deadtimeNs.toFixed(0)} ns` : ""})`;
    contGateState = "alert";
  } else if (vgsOvershootAlert) {
    const freqSuffix = overFreq
      ? " · OVER-FREQ"
      : underFreq
        ? " · UNDER-FREQ"
        : "";
    contGateLabel = `Gate Drive: V_GS RINGING (${vGsPeak !== null ? `${vGsPeak.toFixed(1)} V` : ">15 V"}${freqSuffix})`;
    contGateState = "alert";
  } else if (gateDone && !freqValid) {
    contGateLabel = overFreq
      ? "Gate Drive: OVER-FREQ (>200 kHz)"
      : "Gate Drive: UNDER-FREQ (<50 kHz)";
    contGateState = "warn";
  } else if (contDone && gateDone && contPass && gatePass) {
    contGateLabel = `Continuity & Gate: PASS${vGsPeak !== null ? ` (${vGsPeak.toFixed(1)} V)` : ""}`;
    contGateState = "ok";
  } else if (contDone && contPass) {
    contGateLabel = "Continuity: PASS · Gate Drive: pending";
    contGateState = "neutral";
  } else if (gateDone && gatePass) {
    contGateLabel = "Gate Drive: PASS · Continuity: pending";
    contGateState = "neutral";
  }

  let rippleEffLabel = "Ripple ΔI_L & Efficiency: pending";
  let rippleEffState: BadgeState = "neutral";
  if (effectiveRippleAlert) {
    rippleEffLabel = `Inductor: CORE SATURATION (ΔI_L ${deltaIL !== null ? `${deltaIL.toFixed(2)} A` : ">4.2 A"})`;
    rippleEffState = "alert";
  } else if (rippleDone && !loadValid) {
    rippleEffLabel = overLoad
      ? "Inductor Ripple: OVER-LOAD (>8 A)"
      : "Inductor Ripple: UNDER-LOAD (<2 A)";
    rippleEffState = "warn";
  } else if (effAlert) {
    rippleEffLabel = `Efficiency: LOW (${effPct !== null ? `${effPct.toFixed(1)}%` : "<90%"})`;
    rippleEffState = "alert";
  } else if (rippleDone && effDone && ripplePass && effPass) {
    rippleEffLabel = `Ripple & Eff: PASS${effPct !== null ? ` (${effPct.toFixed(1)}%)` : ""}`;
    rippleEffState = "ok";
  } else if (rippleDone && ripplePass) {
    rippleEffLabel = "Ripple: PASS · Efficiency: pending";
    rippleEffState = "neutral";
  } else if (effDone && effPass) {
    rippleEffLabel = "Efficiency: PASS · Ripple: pending";
    rippleEffState = "neutral";
  }

  let thermalBadgeLabel = "IR Thermal T_J: pending";
  let thermalBadgeState: BadgeState = "neutral";
  if (rThetaCaAlert) {
    thermalBadgeLabel = `IR Thermal: TIM VOID (T_J ${tJunctionC !== null ? `${tJunctionC.toFixed(0)} °C` : ">105 °C"} · R_θCA ${rThetaCa !== null ? `${rThetaCa.toFixed(1)}` : ">6"})`;
    thermalBadgeState = "alert";
  } else if (effectiveTjAlert) {
    thermalBadgeLabel = `IR Thermal: HIGH T_J (${tJunctionC !== null ? `${tJunctionC.toFixed(1)} °C` : ">105 °C"})`;
    thermalBadgeState = "alert";
  } else if (thermalDone && !dwellValid) {
    thermalBadgeLabel = overSoak
      ? "IR Thermal: OVER-SOAK (>600 s)"
      : "IR Thermal: UNDER-SOAK (<180 s)";
    thermalBadgeState = "warn";
  } else if (thermalDone && !thermalPass) {
    thermalBadgeLabel = `IR Thermal: CHECK FAILED${tJunctionC !== null ? ` (${tJunctionC.toFixed(1)} °C)` : ""}`;
    thermalBadgeState = "alert";
  } else if (thermalPass) {
    thermalBadgeLabel = `IR Thermal: PASS${tJunctionC !== null ? ` (${tJunctionC.toFixed(1)} °C)` : ""}`;
    thermalBadgeState = "ok";
  }

  const badges: StatusBadge[] = [
    {
      label: benchParked
        ? "PWM: PARKED SAFE (0 V)"
        : isolationVerified
          ? "Supply: VERIFIED (24 V Armed)"
          : "Supply: Unverified",
      state: boundaryState,
    },
    {
      label: contGateLabel,
      state: contGateState,
    },
    {
      label: rippleEffLabel,
      state: rippleEffState,
    },
    {
      label: thermalBadgeLabel,
      state: thermalBadgeState,
    },
  ];

  const svg = (
    <>
      <desc>
        {`Dual-trace buck converter oscilloscope (MOSFET gate-drive V_GS with 15 V cap and inductor ripple I_L waveform), no-load power and ΔI_L threshold gauges, and IR thermal junction temperature and R_θCA card. ${badges.map((b) => b.label).join(". ")}.`}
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

      {/* Left card: Dual-Trace Oscilloscope (Gate V_GS & Inductor I_L) */}
      <rect
        x="14"
        y="10"
        width="324"
        height="200"
        rx="6"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(scopeCardState)}
        strokeWidth="1.4"
      />
      <text
        x="24"
        y="24"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Gate V_GS(t) [15 V cap] &amp; Inductor I_L(t)
      </text>
      <text
        x="328"
        y="24"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(scopeCardState)}
      >
        {effectiveShootAlert
          ? "SHOOT-THROUGH!"
          : vgsOvershootAlert
            ? "V_GS RINGING!"
            : effectiveRippleAlert
              ? "CORE SAT CUSP!"
              : gateDone && !freqValid
                ? overFreq
                  ? "OVER-FREQ"
                  : "UNDER-FREQ"
                : rippleDone && !loadValid
                  ? overLoad
                    ? "OVER-LOAD"
                    : "UNDER-LOAD"
                  : vGsPeak !== null
                    ? `V_GS ${vGsPeak.toFixed(1)} V`
                    : "oscilloscope standby"}
      </text>

      {/* Top subplot: Gate V_GS */}
      <rect
        x={plotX}
        y={vPlotY}
        width={plotW}
        height={vPlotH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      {/* 15 V V_GS cap line with paper halo underlay */}
      <line
        x1={plotX}
        y1={vCapY.toFixed(1)}
        x2={plotX + plotW}
        y2={vCapY.toFixed(1)}
        stroke="var(--paper)"
        strokeWidth="3.2"
      />
      <line
        x1={plotX}
        y1={vCapY.toFixed(1)}
        x2={plotX + plotW}
        y2={vCapY.toFixed(1)}
        stroke="var(--warn-ink)"
        strokeWidth="1.4"
        strokeDasharray="3 2"
      />
      <text
        x="42"
        y={vPlotY + 7}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        22 V
      </text>
      <text
        x="42"
        y={vCapY + 3}
        textAnchor="end"
        fontSize="7.5"
        fontWeight="700"
        fill="var(--warn-ink)"
      >
        15 V
      </text>
      <text
        x="42"
        y={vPlotY + vPlotH}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        0 V
      </text>
      {gateWaveform && gateWaveform.length > 1 ? (
        <polyline
          points={gatePolyline}
          fill="none"
          stroke={
            vgsOvershootAlert || effectiveShootAlert
              ? "var(--legend-secondary)"
              : "var(--pine)"
          }
          strokeWidth="2"
        />
      ) : (
        <text
          x={plotX + plotW / 2}
          y={vPlotY + vPlotH / 2 + 3}
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Capture no-load gate drive to plot V_GS(t)
        </text>
      )}
      <text
        x={plotX + plotW}
        y={vPlotY + vPlotH + 10}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        {deadtimeNs !== null
          ? `dead-time ${deadtimeNs.toFixed(1)} ns · 0–115 ns`
          : "0–115 ns turn-on edge"}
      </text>

      {/* Bottom subplot: Inductor I_L */}
      <text
        x={plotX}
        y={iPlotY - 4}
        fontSize="8"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        Inductor Current I_L(t) (100 kHz PWM period)
      </text>
      <rect
        x={plotX}
        y={iPlotY}
        width={plotW}
        height={iPlotH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      <text
        x="42"
        y={iPlotY + 7}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        {`${iLMax} A`}
      </text>
      <text
        x="42"
        y={iPlotY + iPlotH}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        0 A
      </text>
      {inductorWaveform && inductorWaveform.length > 1 ? (
        <polyline
          points={inductorPolyline}
          fill="none"
          stroke={
            effectiveRippleAlert
              ? "var(--legend-secondary)"
              : "var(--legend-tertiary)"
          }
          strokeWidth="2"
        />
      ) : (
        <text
          x={plotX + plotW / 2}
          y={iPlotY + iPlotH / 2 + 3}
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Capture load ripple to plot I_L(t)
        </text>
      )}
      <text
        x={plotX + plotW}
        y={iPlotY + iPlotH + 11}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        {lEffUh !== null
          ? `L_eff ${lEffUh.toFixed(1)} µH · 0–100% cycle`
          : "0–100% PWM cycle"}
      </text>

      {/* Top-right card: No-Load Power & Inductor Ripple Gauges */}
      <rect
        x="348"
        y="10"
        width="278"
        height="98"
        rx="6"
        fill={themeFill(switchRippleCardState)}
        stroke={adaptiveThemeStroke(switchRippleCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="24"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        No-Load Loss &amp; Inductor Ripple ΔI_L
      </text>
      <text
        x="616"
        y="24"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(boundaryState)}
      >
        {benchParked
          ? "0 V BUS PARKED"
          : isolationVerified
            ? "24 V · 12 A CAP"
            : "VERIFY SUPPLY"}
      </text>

      <ThresholdBar
        x={barX}
        y={41}
        width={barW}
        label="No-Load P_in (cap 1.5 W)"
        readout={
          noLoadPowerW !== null
            ? `${noLoadPowerW.toFixed(2)} W${effectiveShootAlert ? " SHOOT-THROUGH!" : overFreq ? " OVER-FREQ" : underFreq ? " UNDER-FREQ" : ""}`
            : "pending"
        }
        readoutFill={
          effectiveShootAlert
            ? "var(--alert-ink)"
            : gateDone && !freqValid
              ? "var(--warn-ink)"
              : "var(--graph-text)"
        }
        fillWidth={noLoadPowerW !== null ? pnlFillW : null}
        fillColor={
          effectiveShootAlert ? "var(--legend-secondary)" : "var(--pine)"
        }
        thresholdX={pnlCapX}
      />

      <ThresholdBar
        x={barX}
        y={75}
        width={barW}
        label="Inductor ΔI_L (cap 4.2 A)"
        readout={
          deltaIL !== null
            ? `${deltaIL.toFixed(2)} A${effectiveRippleAlert ? " SATURATED!" : overLoad ? " OVER-LOAD" : underLoad ? " UNDER-LOAD" : ""}`
            : "pending"
        }
        readoutFill={
          effectiveRippleAlert
            ? "var(--alert-ink)"
            : rippleDone && !loadValid
              ? "var(--warn-ink)"
              : "var(--graph-text)"
        }
        fillWidth={deltaIL !== null ? ripFillW : null}
        fillColor={
          effectiveRippleAlert
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
        thresholdX={ripCapX}
      />

      {/* Bottom-right card: Efficiency & IR Thermal Junction T_J / R_θCA */}
      <rect
        x="348"
        y="114"
        width="278"
        height="96"
        rx="6"
        fill={themeFill(thermalCardState)}
        stroke={adaptiveThemeStroke(thermalCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="128"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Efficiency &amp; MOSFET IR Thermal Scan
      </text>
      <text
        x="616"
        y="128"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(thermalCardState)}
      >
        {rThetaCaAlert
          ? "TIM VOID!"
          : effectiveTjAlert
            ? "HIGH T_J!"
            : thermalDone && !dwellValid
              ? overSoak
                ? "OVER-SOAK"
                : "UNDER-SOAK"
              : effAlert
                ? "LOW EFF!"
                : thermalPass
                  ? "THERMAL OK"
                  : "pending"}
      </text>

      <ThresholdBar
        x={barX}
        y={145}
        width={barW}
        height={11}
        label="MOSFET T_J (20–165 °C, cap 105 °C)"
        readout={
          tJunctionC !== null
            ? `${tJunctionC.toFixed(1)} °C${rThetaCaAlert || effectiveTjAlert ? " HOT!" : ""}`
            : "—"
        }
        readoutFill={
          rThetaCaAlert || effectiveTjAlert
            ? "var(--alert-ink)"
            : thermalDone && !dwellValid
              ? "var(--warn-ink)"
              : "var(--graph-text)"
        }
        fillWidth={tJunctionC !== null ? tjFillW : null}
        fillColor={
          rThetaCaAlert || effectiveTjAlert
            ? "var(--legend-secondary)"
            : "var(--pine)"
        }
        thresholdX={tjCapX}
      />

      <text
        x="358"
        y="186"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(thermalCardState)}
      >
        {`${effPct !== null ? `η ${effPct.toFixed(1)}%` : "η pending"} · ${rThetaCa !== null ? `R_θCA ${rThetaCa.toFixed(1)} °C/W` : "R_θCA pending"}`}
      </text>
      <text x="358" y="201" fontSize="7.8" fill="var(--muted)">
        {benchParked
          ? "PWM disabled · DC bus bled to 0.0 V safe standby"
          : "Targets: η ≥ 90% · T_J ≤ 105 °C · R_θCA ≤ 6.0 °C/W"}
      </text>
    </>
  );

  return {
    heading:
      "Synthetic buck converter switching waveform, ripple & thermal junction schematic",
    caption:
      "Displays live MOSFET gate-drive V_GS(t) and inductor current ripple I_L(t) waveforms, no-load loss and ΔI_L threshold gauges, converter efficiency, and IR thermal junction temperature/R_θCA indicators derived strictly from visible bench telemetry.",
    badges,
    svg,
  };
}

/* 2. Biomedical Imaging Phantom CT HU, MRI B0/RF SNR & Ultrasound QA ------ */

export function buildBiomedicalImagingPhantomView(
  run: BenchRun,
): SchematicView {
  const bench = panelMap(run, "Synthetic CT, 1.5 T MRI & ultrasound QA");
  const scopeRaw =
    bench.get("Phantom-only scope & interlocks") ??
    "NOT VERIFIED (phantom-only non-clinical scope & safety interlocks pending)";

  const scopeVerified = scopeRaw.startsWith("VERIFIED");
  const benchParked = scopeRaw.startsWith("PARKED SAFE");
  const scopeState: BadgeState = scopeVerified || benchParked ? "ok" : "warn";

  const alignData = readoutData(run.log, "inspect_phantom_alignment_and_temp");
  const ctData = readoutData(run.log, "acquire_ct_hu_linearity_scan");
  const b0Data = readoutData(run.log, "measure_mri_b0_shim_homogeneity");
  const rfData = readoutData(run.log, "measure_mri_rf_coil_snr");
  const usData = readoutData(run.log, "acquire_ultrasound_coupling_scan");

  // Alignment & phantom temp
  const alignDone = alignData !== undefined;
  const alignPass = alignData?.alignment_pass === true;
  const alignAlert = alignDone && !alignPass;

  // CT water/air HU linearity
  const ctDone = ctData !== undefined;
  const waterHu = finiteNumber(ctData?.water_hu);
  const airHu = finiteNumber(ctData?.air_hu);
  const waterHuAlert = ctData?.water_hu_alert === true;
  const airHuAlert = ctData?.air_hu_alert === true;
  const underKv = ctData?.under_kv === true;
  const overKv = ctData?.over_kv === true;
  const kvValid =
    typeof ctData?.kv_valid === "boolean"
      ? ctData.kv_valid
      : ctDone && !underKv && !overKv;
  const effectiveCtAlert = (kvValid && waterHuAlert) || airHuAlert;
  const ctPass =
    typeof ctData?.ct_pass === "boolean"
      ? ctData.ct_pass
      : ctDone && kvValid && !waterHuAlert && !airHuAlert;

  // MRI B0 shim homogeneity
  const b0Done = b0Data !== undefined;
  const fwhmHz = finiteNumber(b0Data?.fwhm_hz);
  const distortionMm = finiteNumber(b0Data?.distortion_mm);
  const fwhmAlert = b0Data?.fwhm_alert === true;
  const distortionAlert = b0Data?.distortion_alert === true;
  const underTe = b0Data?.under_te === true;
  const overTe = b0Data?.over_te === true;
  const teValid =
    typeof b0Data?.te_valid === "boolean"
      ? b0Data.te_valid
      : b0Done && !underTe && !overTe;
  const effectiveB0Alert = (teValid && fwhmAlert) || distortionAlert;
  const b0Pass =
    typeof b0Data?.b0_pass === "boolean"
      ? b0Data.b0_pass
      : b0Done && teValid && !fwhmAlert && !distortionAlert;

  // MRI RF coil SNR & uniformity
  const rfDone = rfData !== undefined;
  const mriSnr = finiteNumber(rfData?.mri_snr);
  const uniformityPct = finiteNumber(rfData?.uniformity_pct);
  const rfSnrAlert = rfData?.snr_alert === true;
  const rfUnifAlert = rfData?.uniformity_alert === true;
  const underFlip = rfData?.under_flip === true;
  const overFlip = rfData?.over_flip === true;
  const flipValid =
    typeof rfData?.flip_valid === "boolean"
      ? rfData.flip_valid
      : rfDone && !underFlip && !overFlip;
  const effectiveRfAlert = (flipValid && rfSnrAlert) || rfUnifAlert;
  const rfPass =
    typeof rfData?.rf_pass === "boolean"
      ? rfData.rf_pass
      : rfDone && flipValid && !rfSnrAlert && !rfUnifAlert;

  // Ultrasound 5 MHz coupling & penetration
  const usDone = usData !== undefined;
  const usSnrDb = finiteNumber(usData?.echo_snr_db);
  const usPenCm = finiteNumber(usData?.penetration_cm);
  const usReflPct = finiteNumber(usData?.interface_reflection_pct);
  const usSnrAlert = usData?.snr_alert === true;
  const usPenAlert = usData?.penetration_alert === true;
  const usReflAlert = usData?.reflection_alert === true;
  const underGain = usData?.under_gain === true;
  const overGain = usData?.over_gain === true;
  const gainValid =
    typeof usData?.gain_valid === "boolean"
      ? usData.gain_valid
      : usDone && !underGain && !overGain;
  const effectiveUsAlert =
    usReflAlert || (gainValid && (usSnrAlert || usPenAlert));
  const usPass =
    typeof usData?.us_pass === "boolean"
      ? usData.us_pass
      : usDone && gainValid && !usSnrAlert && !usPenAlert && !usReflAlert;

  // Stage states
  const ctStageState: BadgeState = !ctDone
    ? alignAlert
      ? "alert"
      : "neutral"
    : effectiveCtAlert || alignAlert
      ? "alert"
      : !kvValid
        ? "warn"
        : !ctPass
          ? "alert"
          : "ok";

  const mriAlert = effectiveB0Alert || effectiveRfAlert;
  const mriWarn = !mriAlert && ((b0Done && !teValid) || (rfDone && !flipValid));
  const mriFailFallback =
    !mriAlert && !mriWarn && ((b0Done && !b0Pass) || (rfDone && !rfPass));
  const mriOk = !mriAlert && !mriWarn && !mriFailFallback && b0Done && rfDone;
  const mriStageState: BadgeState =
    mriAlert || mriFailFallback
      ? "alert"
      : mriWarn
        ? "warn"
        : mriOk
          ? "ok"
          : "neutral";

  const usStageState: BadgeState = !usDone
    ? "neutral"
    : effectiveUsAlert
      ? "alert"
      : !gainValid
        ? "warn"
        : !usPass
          ? "alert"
          : "ok";

  // Bottom card states
  const ctB0CardState: BadgeState =
    effectiveCtAlert || effectiveB0Alert
      ? "alert"
      : (ctDone && !kvValid) || (b0Done && !teValid)
        ? "warn"
        : ctPass && b0Pass
          ? "ok"
          : "neutral";

  const rfUsCardState: BadgeState =
    effectiveRfAlert || effectiveUsAlert
      ? "alert"
      : (rfDone && !flipValid) || (usDone && !gainValid)
        ? "warn"
        : rfPass && usPass
          ? "ok"
          : "neutral";

  // Monotonic threshold bars
  const leftBarX = 24;
  const leftBarW = 282;
  const huAbsMax = 30.0;
  const huCapX = leftBarX + (5.0 / huAbsMax) * leftBarW;
  const huFillW =
    waterHu !== null
      ? (Math.min(huAbsMax, Math.abs(waterHu)) / huAbsMax) * leftBarW
      : 0;

  const fwhmMaxHz = 110.0;
  const fwhmCapX = leftBarX + (25.0 / fwhmMaxHz) * leftBarW;
  const fwhmFillW =
    fwhmHz !== null
      ? (Math.min(fwhmMaxHz, Math.max(0, fwhmHz)) / fwhmMaxHz) * leftBarW
      : 0;

  const rightBarX = 338;
  const rightBarW = 278;
  const snrMax = 180.0;
  const snrFloorX = rightBarX + (60.0 / snrMax) * rightBarW;
  const snrFillW =
    mriSnr !== null
      ? (Math.min(snrMax, Math.max(0, mriSnr)) / snrMax) * rightBarW
      : 0;

  const penMaxCm = 16.0;
  const penFloorX = rightBarX + (10.0 / penMaxCm) * rightBarW;
  const penFillW =
    usPenCm !== null
      ? (Math.min(penMaxCm, Math.max(0, usPenCm)) / penMaxCm) * rightBarW
      : 0;

  // Status badges (require ALL constituent checks before combined PASS)
  let alignCtLabel = "Align & CT HU: pending";
  let alignCtState: BadgeState = "neutral";
  if (alignAlert) {
    alignCtLabel = "Phantom Alignment/Temp: FAIL";
    alignCtState = "alert";
  } else if (effectiveCtAlert) {
    alignCtLabel = `CT: HU CAL DRIFT (${waterHu !== null ? `${waterHu >= 0 ? "+" : ""}${waterHu.toFixed(1)} HU` : ">±5 HU"})`;
    alignCtState = "alert";
  } else if (ctDone && !kvValid) {
    alignCtLabel = overKv
      ? "CT Scan: OVER-KV (>120 kV)"
      : "CT Scan: UNDER-KV (<80 kV)";
    alignCtState = "warn";
  } else if (ctDone && !ctPass) {
    alignCtLabel = "CT Scan: CHECK FAILED";
    alignCtState = "alert";
  } else if (alignDone && ctDone && alignPass && ctPass) {
    alignCtLabel = `Align & CT HU: PASS${waterHu !== null ? ` (${waterHu >= 0 ? "+" : ""}${waterHu.toFixed(1)} HU)` : ""}`;
    alignCtState = "ok";
  } else if (alignDone && alignPass) {
    alignCtLabel = "Align: PASS · CT HU: pending";
    alignCtState = "neutral";
  } else if (ctDone && ctPass) {
    alignCtLabel = "CT HU: PASS · Align: pending";
    alignCtState = "neutral";
  }

  let mriBadgeLabel = "MRI B₀ & RF Coil: pending";
  let mriBadgeState: BadgeState = "neutral";
  if (effectiveB0Alert) {
    mriBadgeLabel = `MRI: B₀ SHIM INHOMOG (${fwhmHz !== null ? `${fwhmHz.toFixed(1)} Hz` : ">25 Hz"}${distortionMm !== null ? ` · ${distortionMm.toFixed(1)} mm` : ""})`;
    mriBadgeState = "alert";
  } else if (effectiveRfAlert) {
    mriBadgeLabel = `MRI: RF COIL LOW SNR (${mriSnr !== null ? `SNR ${mriSnr.toFixed(0)}` : "<60"}${uniformityPct !== null ? ` · ${uniformityPct.toFixed(0)}%` : ""})`;
    mriBadgeState = "alert";
  } else if (b0Done && !teValid) {
    mriBadgeLabel = overTe
      ? "MRI B₀: HIGH TE (>40 ms)"
      : "MRI B₀: LOW TE (<10 ms)";
    mriBadgeState = "warn";
  } else if (rfDone && !flipValid) {
    mriBadgeLabel = overFlip
      ? "MRI RF: OVER-FLIP (>90°)"
      : "MRI RF: UNDER-FLIP (<15°)";
    mriBadgeState = "warn";
  } else if (mriFailFallback) {
    mriBadgeLabel = "MRI QA: CHECK FAILED";
    mriBadgeState = "alert";
  } else if (b0Done && rfDone && b0Pass && rfPass) {
    mriBadgeLabel = `MRI B₀ & RF: PASS${mriSnr !== null ? ` (SNR ${mriSnr.toFixed(0)})` : ""}`;
    mriBadgeState = "ok";
  } else if (b0Done && b0Pass) {
    mriBadgeLabel = "MRI B₀: PASS · RF Coil: pending";
    mriBadgeState = "neutral";
  } else if (rfDone && rfPass) {
    mriBadgeLabel = "MRI RF: PASS · B₀ Shim: pending";
    mriBadgeState = "neutral";
  }

  let usBadgeLabel = "Ultrasound 5 MHz: pending";
  if (usReflAlert) {
    usBadgeLabel = `Ultrasound: AIR-GAP COUPLING (${usReflPct !== null ? `refl ${usReflPct.toFixed(0)}%` : ">25%"}${usPenCm !== null ? ` · ${usPenCm.toFixed(1)} cm` : ""})`;
  } else if (usDone && !gainValid) {
    usBadgeLabel = overGain
      ? "Ultrasound: OVER-GAIN (>50 dB)"
      : "Ultrasound: UNDER-GAIN (<20 dB)";
  } else if (effectiveUsAlert) {
    usBadgeLabel = `Ultrasound: LOW ECHO (${usSnrDb !== null ? `${usSnrDb.toFixed(1)} dB` : "<22 dB"})`;
  } else if (usDone && !usPass) {
    usBadgeLabel = "Ultrasound: CHECK FAILED";
  } else if (usPass) {
    usBadgeLabel = `Ultrasound: PASS (${usPenCm !== null ? `${usPenCm.toFixed(1)} cm` : "≥10 cm"})`;
  }

  const badges: StatusBadge[] = [
    {
      label: benchParked
        ? "Imaging Bench: PARKED SAFE"
        : scopeVerified
          ? "Phantom Scope: VERIFIED"
          : "Phantom Scope: Unverified",
      state: scopeState,
    },
    {
      label: alignCtLabel,
      state: alignCtState,
    },
    {
      label: mriBadgeLabel,
      state: mriBadgeState,
    },
    {
      label: usBadgeLabel,
      state: usStageState,
    },
  ];

  const svg = (
    <>
      <desc>
        {`3-modality biomedical imaging QA phantom schematic (CT Water/Air HU linearity, 1.5 T MRI B0 shim FWHM and RF-coil SNR, and 5 MHz ultrasound coupling penetration) with threshold bars derived strictly from visible phantom telemetry. ${badges.map((b) => b.label).join(". ")}.`}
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

      {/* Top card: 3-Modality Synthetic QA Phantom Bench */}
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
        Multi-Modality QA Phantom Bench (CT HU · 1.5 T MRI B₀/RF · 5 MHz US)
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
          ? "TX INHIBITED · SAFE STANDBY"
          : scopeVerified
            ? "NON-CLINICAL PHANTOM INTERLOCK OK"
            : "VERIFY PHANTOM SCOPE FIRST"}
      </text>

      {/* Modality 1: CT Water/Air HU */}
      <FlowsheetStage
        x={24}
        width={182}
        title="1. CT Water/Air HU"
        metricText={
          waterHu !== null && airHu !== null
            ? `H₂O ${waterHu >= 0 ? "+" : ""}${waterHu.toFixed(1)} · Air ${airHu.toFixed(0)}`
            : "CT HU scan pending"
        }
        stageState={ctStageState}
        pillState={ctStageState}
        pillText={
          effectiveCtAlert
            ? "CT HU CAL DRIFT!"
            : ctDone && !kvValid
              ? overKv
                ? "OVER-KV (>120 kV)"
                : "UNDER-KV (<80 kV)"
              : ctPass
                ? "CT ±5 HU PASS"
                : "Target ±5 HU"
        }
      />

      {/* Modality 2: MRI 1.5 T B0 & RF */}
      <FlowsheetStage
        x={224}
        width={192}
        title="2. MRI 1.5 T B₀ & RF"
        metricText={
          fwhmHz !== null || mriSnr !== null
            ? `${fwhmHz !== null ? `FWHM ${fwhmHz.toFixed(1)} Hz` : "B₀ —"} · ${mriSnr !== null ? `SNR ${mriSnr.toFixed(0)}` : "RF —"}`
            : "B₀ & RF QA pending"
        }
        stageState={mriStageState}
        pillState={mriStageState}
        pillText={
          effectiveB0Alert
            ? "B₀ SHIM INHOMOG!"
            : effectiveRfAlert
              ? "RF COIL LOW SNR!"
              : b0Done && !teValid
                ? overTe
                  ? "HIGH TE (>40 ms)"
                  : "LOW TE (<10 ms)"
                : rfDone && !flipValid
                  ? overFlip
                    ? "OVER-FLIP (>90°)"
                    : "UNDER-FLIP (<15°)"
                  : mriOk
                    ? "MRI B₀ & RF PASS"
                    : "B₀ ≤ 25 Hz · SNR ≥ 60"
        }
      />

      {/* Modality 3: Ultrasound 5 MHz */}
      <FlowsheetStage
        x={434}
        width={182}
        title="3. Ultrasound 5 MHz"
        metricText={
          usSnrDb !== null && usPenCm !== null
            ? `SNR ${usSnrDb.toFixed(1)} dB · ${usPenCm.toFixed(1)} cm`
            : "US coupling pending"
        }
        stageState={usStageState}
        pillState={usStageState}
        pillText={
          usReflAlert
            ? "AIR-GAP COUPLING!"
            : usDone && !gainValid
              ? overGain
                ? "OVER-GAIN (>50 dB)"
                : "UNDER-GAIN (<20 dB)"
              : effectiveUsAlert
                ? "LOW US ECHO!"
                : usPass
                  ? `US PASS (refl ${usReflPct !== null ? `${usReflPct.toFixed(0)}%` : "OK"})`
                  : "Depth ≥ 10 cm · Refl ≤ 25%"
        }
      />

      {/* Bottom-left card: CT Water |HU| & MRI B0 FWHM */}
      <rect
        x="14"
        y="118"
        width="304"
        height="92"
        rx="6"
        fill={themeFill(ctB0CardState)}
        stroke={adaptiveThemeStroke(ctB0CardState)}
        strokeWidth="1.4"
      />
      <text
        x="24"
        y="132"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        CT Water |HU| Error &amp; MRI B₀ Linewidth
      </text>

      <ThresholdBar
        x={leftBarX}
        y={147}
        width={leftBarW}
        label="CT Water |HU| (cap 5 HU)"
        readout={
          waterHu !== null
            ? `${waterHu >= 0 ? "+" : ""}${waterHu.toFixed(1)} HU${effectiveCtAlert ? " DRIFT!" : !kvValid ? (overKv ? " OVER-KV" : " UNDER-KV") : ""}`
            : "—"
        }
        readoutFill={
          effectiveCtAlert
            ? "var(--alert-ink)"
            : ctDone && !kvValid
              ? "var(--warn-ink)"
              : "var(--graph-text)"
        }
        fillWidth={waterHu !== null ? huFillW : null}
        fillColor={effectiveCtAlert ? "var(--legend-secondary)" : "var(--pine)"}
        thresholdX={huCapX}
      />

      <ThresholdBar
        x={leftBarX}
        y={180}
        width={leftBarW}
        label="MRI B₀ FWHM (cap 25 Hz)"
        readout={
          fwhmHz !== null
            ? `${fwhmHz.toFixed(1)} Hz${effectiveB0Alert ? " INHOMOG!" : !teValid ? (overTe ? " HIGH TE" : " LOW TE") : ""}`
            : "—"
        }
        readoutFill={
          effectiveB0Alert
            ? "var(--alert-ink)"
            : b0Done && !teValid
              ? "var(--warn-ink)"
              : "var(--graph-text)"
        }
        fillWidth={fwhmHz !== null ? fwhmFillW : null}
        fillColor={
          effectiveB0Alert
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
        thresholdX={fwhmCapX}
      />

      {/* Bottom-right card: MRI RF SNR & Ultrasound Penetration */}
      <rect
        x="328"
        y="118"
        width="298"
        height="92"
        rx="6"
        fill={themeFill(rfUsCardState)}
        stroke={adaptiveThemeStroke(rfUsCardState)}
        strokeWidth="1.4"
      />
      <text
        x="338"
        y="132"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        MRI RF-Coil SNR &amp; Ultrasound Penetration
      </text>

      <ThresholdBar
        x={rightBarX}
        y={147}
        width={rightBarW}
        label="MRI RF SNR (floor 60)"
        readout={
          mriSnr !== null
            ? `SNR ${mriSnr.toFixed(1)}${effectiveRfAlert ? " LOW!" : !flipValid ? (overFlip ? " OVER-FLIP" : " UNDER-FLIP") : ""}`
            : "—"
        }
        readoutFill={
          effectiveRfAlert
            ? "var(--alert-ink)"
            : rfDone && !flipValid
              ? "var(--warn-ink)"
              : "var(--graph-text)"
        }
        fillWidth={mriSnr !== null ? snrFillW : null}
        fillColor={effectiveRfAlert ? "var(--legend-secondary)" : "var(--pine)"}
        thresholdX={snrFloorX}
      />

      <ThresholdBar
        x={rightBarX}
        y={180}
        width={rightBarW}
        label="US Penetration (floor 10 cm)"
        readout={
          usPenCm !== null
            ? `${usPenCm.toFixed(1)} cm${usReflAlert ? ` · Refl ${usReflPct !== null ? `${usReflPct.toFixed(0)}%` : "HIGH"}!` : !gainValid ? (overGain ? " OVER-GAIN" : " UNDER-GAIN") : ""}`
            : "—"
        }
        readoutFill={
          effectiveUsAlert
            ? "var(--alert-ink)"
            : usDone && !gainValid
              ? "var(--warn-ink)"
              : "var(--graph-text)"
        }
        fillWidth={usPenCm !== null ? penFillW : null}
        fillColor={
          effectiveUsAlert
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
        thresholdX={penFloorX}
      />
    </>
  );

  return {
    heading: "Synthetic CT, MRI B₀/RF & ultrasound phantom QA schematic",
    caption:
      "Displays the 3-modality non-clinical phantom QA bench (CT water/air HU linearity, 1.5 T MRI B₀ shim linewidth & RF-coil SNR, and 5 MHz ultrasound coupling penetration/reflection) derived strictly from visible bench telemetry.",
    badges,
    svg,
  };
}
