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

type TransferPoint = {
  v_gs_v: number;
  i_d_ma: number;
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
  height = 12,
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

/* 1. Semiconductor MOSFET I-V, Gate-Leakage & Photodiode Responsivity ------ */

export function buildSemiconductorMosfetPhotodiodeView(
  run: BenchRun,
): SchematicView {
  const bench = panelMap(run, "Synthetic semiconductor probe-station");
  const boundaryRaw =
    bench.get("ESD grounding & SMU compliance") ??
    "NOT VERIFIED (ESD grounding & SMU compliance boundary pending)";

  const esdVerified = boundaryRaw.startsWith("VERIFIED");
  const smuParked = boundaryRaw.startsWith("PARKED SAFE");
  const boundaryState: BadgeState = esdVerified || smuParked ? "ok" : "warn";

  const contData = readoutData(run.log, "check_probe_continuity_zero_bias");
  const gateData = readoutData(run.log, "measure_gate_leakage");
  const transferData = readoutData(run.log, "sweep_mosfet_transfer");
  const outputData = readoutData(run.log, "sweep_mosfet_output");
  const pdData = readoutData(run.log, "measure_photodiode_responsivity");

  // Probe continuity
  const contDone = contData !== undefined;
  const contPass = contData?.continuity_pass === true;
  const contAlert = contDone && !contPass;

  // Gate-oxide leakage I_G
  const gateDone = gateData !== undefined;
  const iGNa = finiteNumber(gateData?.i_g_na);
  const gateLeakAlert = gateData?.gate_leakage_alert === true;
  const gateOverStress = gateData?.over_stress === true;
  const gateUnderStress = gateData?.under_stress === true;
  const gateStressValid =
    typeof gateData?.stress_valid === "boolean"
      ? gateData.stress_valid
      : gateDone && !gateOverStress && !gateUnderStress;
  const gatePass = gateDone && gateStressValid && !gateLeakAlert;

  // MOSFET transfer sweep I_D(V_GS)
  const transferDone = transferData !== undefined;
  const vTh = finiteNumber(transferData?.v_th_v);
  const peakGm = finiteNumber(transferData?.peak_gm_ms);
  const vthAlert = transferData?.vth_alert === true;
  const transferOverBias = transferData?.over_bias === true;
  const transferUnderBias = transferData?.under_bias === true;
  const transferBiasValid =
    typeof transferData?.bias_valid === "boolean"
      ? transferData.bias_valid
      : transferDone && !transferOverBias && !transferUnderBias;
  const transferCompTrip = transferData?.compliance_tripped === true;
  const transferPass =
    transferDone && transferBiasValid && !vthAlert && !transferCompTrip;

  const transferPoints: TransferPoint[] | null = Array.isArray(
    transferData?.transfer_points,
  )
    ? transferData.transfer_points
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const vGs = finiteNumber(rec.v_gs_v);
          const iD = finiteNumber(rec.i_d_ma);
          if (vGs === null || iD === null) return null;
          return { v_gs_v: vGs, i_d_ma: iD };
        })
        .filter((pt): pt is TransferPoint => pt !== null && pt.v_gs_v >= 0)
    : null;

  // MOSFET output sweep I_D(V_DS) & linear R_on
  const outputDone = outputData !== undefined;
  const rOnOhm = finiteNumber(outputData?.r_on_ohm);
  const ronAlert = outputData?.ron_alert === true;
  const outputOverStep = outputData?.over_step === true;
  const outputUnderStep = outputData?.under_step === true;
  const outputCompTrip = outputData?.compliance_tripped === true;
  const outputStepValid =
    typeof outputData?.step_valid === "boolean"
      ? outputData.step_valid
      : outputDone && !outputOverStep && !outputUnderStep;
  const effectiveRonAlert = outputStepValid && ronAlert;
  const outputPass =
    outputDone && outputStepValid && !ronAlert && !outputCompTrip;

  // 850 nm photodiode dark current, illuminated current & optical SNR
  const pdDone = pdData !== undefined;
  const iDarkNa = finiteNumber(pdData?.i_dark_na);
  const iIllumUa = finiteNumber(pdData?.i_illum_ua);
  const opticalSnrDb = finiteNumber(pdData?.optical_snr_db);
  const darkAlert = pdData?.dark_alert === true;
  const respAlert = pdData?.resp_alert === true;
  const snrAlert = pdData?.snr_alert === true;
  const pdOverPower = pdData?.over_power === true;
  const pdUnderPower = pdData?.under_power === true;
  const pdPowerValid =
    typeof pdData?.power_valid === "boolean"
      ? pdData.power_valid
      : pdDone && !pdOverPower && !pdUnderPower;
  const pdPass =
    typeof pdData?.photodiode_pass === "boolean"
      ? pdData.photodiode_pass
      : pdDone && pdPowerValid && !darkAlert && !respAlert && !snrAlert;

  // Card states
  const transferCardState: BadgeState = !transferDone
    ? "neutral"
    : vthAlert || transferCompTrip
      ? "alert"
      : !transferBiasValid
        ? "warn"
        : "ok";

  const gateRonCardState: BadgeState =
    gateLeakAlert || effectiveRonAlert || outputCompTrip
      ? "alert"
      : (gateDone && !gateStressValid) || (outputDone && !outputStepValid)
        ? "warn"
        : gatePass && outputPass
          ? "ok"
          : "neutral";

  const pdCardState: BadgeState = !pdDone
    ? "neutral"
    : darkAlert || respAlert || snrAlert
      ? "alert"
      : !pdPowerValid
        ? "warn"
        : !pdPass
          ? "alert"
          : "ok";

  // Transfer curve plot geometry (left card: x=46..326, y=34..176)
  const plotX = 46;
  const plotY = 34;
  const plotW = 280;
  const plotH = 142;
  const vGsMax = 3.0;
  const maxPtId =
    transferPoints && transferPoints.length > 0
      ? Math.max(...transferPoints.map((pt) => pt.i_d_ma))
      : 0;
  const iDMax = Math.max(80, Math.ceil((maxPtId + 12) / 40) * 40);

  const sx = (v: number) =>
    plotX + (Math.min(vGsMax, Math.max(0, v)) / vGsMax) * plotW;
  const sy = (id: number) =>
    plotY + plotH - (Math.min(iDMax, Math.max(0, id)) / iDMax) * plotH;

  const transferPolyline =
    transferPoints && transferPoints.length > 1
      ? transferPoints
          .map(
            (pt) => `${sx(pt.v_gs_v).toFixed(1)},${sy(pt.i_d_ma).toFixed(1)}`,
          )
          .join(" ")
      : "";

  // Nominal V_th window [0.65, 0.95] V shaded band
  const vthBandX1 = sx(0.65);
  const vthBandX2 = sx(0.95);

  // Gate leakage bar (0..350 nA, cap 50 nA) & R_on bar (0..300 ohm, cap 120 ohm)
  const metricBarX = 358;
  const metricBarW = 258;
  const igMaxNa = 350;
  const igCapX = metricBarX + (50 / igMaxNa) * metricBarW;
  const igFillW =
    iGNa !== null
      ? (Math.min(igMaxNa, Math.max(0, iGNa)) / igMaxNa) * metricBarW
      : 0;

  const ronMaxOhm = 300;
  const ronCapX = metricBarX + (120 / ronMaxOhm) * metricBarW;
  const ronFillW =
    rOnOhm !== null
      ? (Math.min(ronMaxOhm, Math.max(0, rOnOhm)) / ronMaxOhm) * metricBarW
      : 0;

  // Photodiode dark current on monotonic log10 scale (1 nA..20 µA, cap 200 nA) & illuminated linear bar (0..100 µA)
  const pdBarX = 358;
  const pdBarW = 258;
  const darkLogPos = (na: number) =>
    (Math.log10(Math.min(20000, Math.max(1, na))) / Math.log10(20000)) * pdBarW;
  const darkCapX = pdBarX + darkLogPos(200);
  const darkFillW = iDarkNa !== null ? darkLogPos(iDarkNa) : 0;
  const illumMaxUa = 100;
  const illumFillW =
    iIllumUa !== null
      ? (Math.min(illumMaxUa, Math.max(0, iIllumUa)) / illumMaxUa) * pdBarW
      : 0;

  // Status badges (require ALL constituent checks before combined PASS)
  let probeGateLabel = "Probe & Gate I_G: pending";
  let probeGateState: BadgeState = "neutral";
  if (contAlert) {
    probeGateLabel = "Probe Continuity: FAIL";
    probeGateState = "alert";
  } else if (gateLeakAlert) {
    const stressSuffix = gateOverStress
      ? " · OVER-STRESS"
      : gateUnderStress
        ? " · UNDER-BIAS"
        : "";
    probeGateLabel = `Gate I_G: ${iGNa !== null ? `${iGNa.toFixed(1)} nA` : ">50 nA"} (OXIDE LEAKAGE${stressSuffix})`;
    probeGateState = "alert";
  } else if (gateDone && !gateStressValid) {
    probeGateLabel = gateOverStress
      ? "Gate I_G: OVER-STRESS (>3.0 V)"
      : "Gate I_G: UNDER-BIAS (<1.0 V)";
    probeGateState = "warn";
  } else if (contDone && gateDone && contPass && gatePass) {
    probeGateLabel = `Probe & Gate: PASS${iGNa !== null ? ` (${iGNa.toFixed(1)} nA)` : ""}`;
    probeGateState = "ok";
  } else if (contDone && contPass) {
    probeGateLabel = "Probe: PASS · Gate I_G: pending";
    probeGateState = "neutral";
  } else if (gateDone && gatePass) {
    probeGateLabel = "Gate I_G: PASS · Probe: pending";
    probeGateState = "neutral";
  }

  let mosfetIvLabel = "MOSFET V_th & R_on: pending";
  let mosfetIvState: BadgeState = "neutral";
  if (outputCompTrip || transferCompTrip) {
    mosfetIvLabel = "MOSFET I–V: COMPLIANCE TRIP";
    mosfetIvState = "alert";
  } else if (vthAlert) {
    mosfetIvLabel = `MOSFET: V_th SHIFT (${vTh !== null ? `${vTh.toFixed(3)} V` : "out of spec"})`;
    mosfetIvState = "alert";
  } else if (effectiveRonAlert) {
    mosfetIvLabel = `MOSFET: HIGH R_on (${rOnOhm !== null ? `${rOnOhm.toFixed(1)} Ω` : ">120 Ω"})`;
    mosfetIvState = "alert";
  } else if (transferDone && !transferBiasValid) {
    mosfetIvLabel = transferOverBias
      ? "Transfer: V_DS OVER-STRESS"
      : "Transfer: LOW V_DS";
    mosfetIvState = "warn";
  } else if (outputDone && !outputStepValid) {
    mosfetIvLabel = outputOverStep
      ? "Output: V_GS OVER-STRESS"
      : "Output: LOW V_GS";
    mosfetIvState = "warn";
  } else if (transferDone && outputDone && transferPass && outputPass) {
    mosfetIvLabel = `MOSFET V_th & R_on: PASS${vTh !== null && rOnOhm !== null ? ` (${vTh.toFixed(2)} V · ${rOnOhm.toFixed(0)} Ω)` : ""}`;
    mosfetIvState = "ok";
  } else if (transferDone && transferPass) {
    mosfetIvLabel = "Transfer: PASS · Output: pending";
    mosfetIvState = "neutral";
  } else if (outputDone && outputPass) {
    mosfetIvLabel = "Output: PASS · Transfer: pending";
    mosfetIvState = "neutral";
  }

  let pdBadgeLabel = "Photodiode 850 nm: pending";
  const pdPwrNote = pdOverPower
    ? " · OVER-POWER"
    : pdUnderPower
      ? " · UNDER-POWER"
      : "";
  if (darkAlert) {
    pdBadgeLabel = `Photodiode: DARK SATURATION (${iDarkNa !== null ? `${iDarkNa.toFixed(0)} nA` : ">200 nA"}${opticalSnrDb !== null ? ` · SNR ${opticalSnrDb.toFixed(1)} dB` : ""}${pdPwrNote})`;
  } else if (respAlert) {
    pdBadgeLabel = `Photodiode: LOW RESPONSIVITY (${iIllumUa !== null ? `${iIllumUa.toFixed(2)} µA` : "low"}${opticalSnrDb !== null ? ` · SNR ${opticalSnrDb.toFixed(1)} dB` : ""}${pdPwrNote})`;
  } else if (snrAlert) {
    pdBadgeLabel = `Photodiode: LOW OPTICAL SNR (${opticalSnrDb !== null ? `${opticalSnrDb.toFixed(1)} dB` : "<20 dB"}${pdPwrNote})`;
  } else if (pdDone && !pdPowerValid) {
    pdBadgeLabel = pdOverPower
      ? "Photodiode: OVER-POWER (>150 µW)"
      : "Photodiode: UNDER-POWER (<20 µW)";
  } else if (pdDone && !pdPass) {
    pdBadgeLabel = `Photodiode: CHECK FAILED${opticalSnrDb !== null ? ` (SNR ${opticalSnrDb.toFixed(1)} dB)` : ""}`;
  } else if (pdPass) {
    pdBadgeLabel = `Photodiode: PASS${opticalSnrDb !== null ? ` (SNR ${opticalSnrDb.toFixed(1)} dB)` : ""}`;
  }

  const badges: StatusBadge[] = [
    {
      label: smuParked
        ? "SMU: PARKED SAFE (0 V)"
        : esdVerified
          ? "ESD & SMU: VERIFIED (Armed)"
          : "ESD & SMU: Unverified",
      state: boundaryState,
    },
    {
      label: probeGateLabel,
      state: probeGateState,
    },
    {
      label: mosfetIvLabel,
      state: mosfetIvState,
    },
    {
      label: pdBadgeLabel,
      state: pdCardState,
    },
  ];

  const svg = (
    <>
      <desc>
        {`MOSFET transfer curve I_D(V_GS) with V_th marker, gate-oxide leakage I_G and linear R_on telemetry cards, and dark vs. illuminated 850 nm photodiode current bars. ${badges.map((b) => b.label).join(". ")}.`}
      </desc>
      {/* Theme-adaptive backdrop */}
      <rect
        x="1"
        y="1"
        width="638"
        height="218"
        rx="8"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />

      {/* Left card: MOSFET Transfer Curve I_D(V_GS) with V_th marker */}
      <rect
        x="14"
        y="10"
        width="324"
        height="200"
        rx="6"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(transferCardState)}
        strokeWidth="1.4"
      />
      <text
        x="24"
        y="24"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        MOSFET Transfer I_D(V_GS) &amp; V_th
      </text>
      <text
        x="328"
        y="24"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(transferCardState)}
      >
        {transferCompTrip
          ? "COMPLIANCE TRIP"
          : transferOverBias
            ? "V_DS OVER-STRESS"
            : transferUnderBias
              ? "LOW V_DS"
              : vTh !== null
                ? `V_th ${vTh.toFixed(3)} V${peakGm !== null ? ` · g_m ${peakGm.toFixed(0)} mS` : ""}`
                : "0–3.0 V standby"}
      </text>

      {/* Plot area */}
      <rect
        x={plotX}
        y={plotY}
        width={plotW}
        height={plotH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      {/* Nominal V_th spec window [0.65, 0.95] V */}
      <rect
        x={vthBandX1.toFixed(1)}
        y={plotY + 1}
        width={(vthBandX2 - vthBandX1).toFixed(1)}
        height={plotH - 2}
        fill="var(--ok-bg)"
        opacity="0.7"
      />
      <text
        x={((vthBandX1 + vthBandX2) / 2).toFixed(1)}
        y={plotY + 11}
        textAnchor="middle"
        fontSize="7"
        fontWeight="600"
        fill="var(--ok-ink)"
      >
        spec
      </text>

      {[0.33, 0.67].map((f) => (
        <line
          key={`vx-${f}`}
          x1={(plotX + plotW * f).toFixed(1)}
          y1={plotY}
          x2={(plotX + plotW * f).toFixed(1)}
          y2={plotY + plotH}
          stroke="var(--graph-grid)"
          strokeDasharray="3 3"
        />
      ))}
      {[0.33, 0.67].map((f) => (
        <line
          key={`hy-${f}`}
          x1={plotX}
          y1={(plotY + plotH * f).toFixed(1)}
          x2={plotX + plotW}
          y2={(plotY + plotH * f).toFixed(1)}
          stroke="var(--graph-grid)"
          strokeDasharray="3 3"
        />
      ))}

      {/* Axes */}
      <line
        x1={plotX}
        y1={plotY + plotH}
        x2={plotX + plotW}
        y2={plotY + plotH}
        stroke="var(--graph-axis)"
        strokeWidth="1.2"
      />
      <line
        x1={plotX}
        y1={plotY}
        x2={plotX}
        y2={plotY + plotH}
        stroke="var(--graph-axis)"
        strokeWidth="1.2"
      />

      {/* Y-axis labels */}
      <text
        x="42"
        y={plotY + 6}
        textAnchor="end"
        fontSize="8"
        fill="var(--muted)"
      >
        {iDMax}
      </text>
      <text
        x="42"
        y={plotY + plotH / 2 + 3}
        textAnchor="end"
        fontSize="8"
        fill="var(--muted)"
      >
        {Math.round(iDMax / 2)}
      </text>
      <text
        x="42"
        y={plotY + plotH}
        textAnchor="end"
        fontSize="8"
        fill="var(--muted)"
      >
        0
      </text>
      <text
        x="21"
        y={plotY + plotH / 2}
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="600"
        fill="var(--muted)"
        transform={`rotate(-90 21 ${plotY + plotH / 2})`}
      >
        I_D (mA)
      </text>

      {/* X-axis labels */}
      <text
        x={plotX}
        y="188"
        textAnchor="start"
        fontSize="8"
        fill="var(--muted)"
      >
        0 V
      </text>
      <text
        x={plotX + plotW / 2}
        y="188"
        textAnchor="middle"
        fontSize="8"
        fill="var(--muted)"
      >
        1.5 V
      </text>
      <text
        x={plotX + plotW}
        y="188"
        textAnchor="end"
        fontSize="8"
        fill="var(--muted)"
      >
        3.0 V
      </text>
      <text
        x={plotX + plotW / 2}
        y="202"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="600"
        fill="var(--muted)"
      >
        Gate-Source Voltage V_GS (V)
      </text>

      {transferPoints && transferPoints.length > 1 ? (
        <>
          {vTh !== null && (
            <>
              <line
                x1={sx(vTh).toFixed(1)}
                y1={plotY + 14}
                x2={sx(vTh).toFixed(1)}
                y2={plotY + plotH + 3}
                stroke="var(--paper)"
                strokeWidth="3.2"
              />
              <line
                x1={sx(vTh).toFixed(1)}
                y1={plotY + 14}
                x2={sx(vTh).toFixed(1)}
                y2={plotY + plotH + 3}
                stroke={vthAlert ? "var(--legend-secondary)" : "var(--pine)"}
                strokeWidth="1.6"
                strokeDasharray="3 2"
              />
              <circle
                cx={sx(vTh).toFixed(1)}
                cy={plotY + plotH}
                r="3.4"
                fill={vthAlert ? "var(--legend-secondary)" : "var(--pine)"}
              />
              <text
                x={Math.min(plotX + plotW - 44, sx(vTh) + 4).toFixed(1)}
                y={plotY + 25}
                fontSize="8"
                fontWeight="700"
                fill={vthAlert ? "var(--alert-ink)" : "var(--ok-ink)"}
              >
                {`V_th ${vTh.toFixed(2)}V`}
              </text>
            </>
          )}
          <polyline
            points={transferPolyline}
            fill="none"
            stroke={
              vthAlert || transferCompTrip
                ? "var(--legend-secondary)"
                : "var(--pine)"
            }
            strokeWidth="2.1"
          />
          {transferPoints.map((pt, idx) => (
            <circle
              key={idx}
              cx={sx(pt.v_gs_v).toFixed(1)}
              cy={sy(pt.i_d_ma).toFixed(1)}
              r="2.4"
              fill={
                vthAlert || transferCompTrip
                  ? "var(--legend-secondary)"
                  : "var(--pine)"
              }
              stroke="var(--paper)"
              strokeWidth="0.8"
            />
          ))}
        </>
      ) : (
        <text
          x={plotX + plotW / 2}
          y={plotY + plotH / 2}
          textAnchor="middle"
          fontSize="9"
          fill="var(--muted)"
        >
          Run transfer sweep I_D(V_GS) to plot V_th curve
        </text>
      )}

      {/* Top-right card: Gate Leakage I_G & Linear R_on Telemetry */}
      <rect
        x="348"
        y="10"
        width="278"
        height="100"
        rx="6"
        fill={themeFill(gateRonCardState)}
        stroke={adaptiveThemeStroke(gateRonCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="24"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Gate Leakage I_G &amp; Linear R_on
      </text>
      <text
        x="616"
        y="24"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(boundaryState)}
      >
        {smuParked
          ? "SMU 0 V PARKED"
          : esdVerified
            ? "ESD OK · 160 mA CAP"
            : "VERIFY ESD FIRST"}
      </text>

      {/* Gate leakage gauge (cap 50 nA) */}
      <ThresholdBar
        x={metricBarX}
        y={41}
        width={metricBarW}
        label="Gate I_G (cap 50 nA)"
        readout={
          iGNa !== null
            ? `${iGNa.toFixed(1)} nA${gateLeakAlert ? " LEAK!" : gateOverStress ? " OVER-STRESS" : gateUnderStress ? " UNDER-BIAS" : ""}`
            : "pending"
        }
        readoutFill={
          gateLeakAlert
            ? "var(--alert-ink)"
            : gateDone && !gateStressValid
              ? "var(--warn-ink)"
              : "var(--graph-text)"
        }
        fillWidth={iGNa !== null ? igFillW : null}
        fillColor={gateLeakAlert ? "var(--legend-secondary)" : "var(--pine)"}
        thresholdX={igCapX}
      />

      {/* Linear R_on gauge (cap 120 ohm) */}
      <ThresholdBar
        x={metricBarX}
        y={76}
        width={metricBarW}
        label="Linear R_on (cap 120 Ω)"
        readout={
          outputCompTrip
            ? "COMPLIANCE TRIP!"
            : rOnOhm !== null
              ? `${rOnOhm.toFixed(1)} Ω${outputOverStep ? " OVER-STRESS" : outputUnderStep ? " LOW V_GS" : effectiveRonAlert ? " HIGH R_on!" : ""}`
              : "pending"
        }
        readoutFill={
          effectiveRonAlert || outputCompTrip
            ? "var(--alert-ink)"
            : outputDone && !outputStepValid
              ? "var(--warn-ink)"
              : "var(--graph-text)"
        }
        fillWidth={rOnOhm !== null ? ronFillW : null}
        fillColor={
          effectiveRonAlert || outputCompTrip
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
        thresholdX={ronCapX}
      />

      {/* Bottom-right card: Dark vs Illuminated 850 nm Photodiode Current Bars */}
      <rect
        x="348"
        y="116"
        width="278"
        height="94"
        rx="6"
        fill={themeFill(pdCardState)}
        stroke={adaptiveThemeStroke(pdCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="130"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        850 nm Photodiode: Dark vs. Illuminated
      </text>
      <text
        x="616"
        y="130"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(pdCardState)}
      >
        {!pdDone
          ? "pending"
          : darkAlert
            ? "DARK SAT!"
            : respAlert
              ? "LOW RESP!"
              : snrAlert
                ? "LOW SNR!"
                : pdOverPower
                  ? "OVER-POWER"
                  : pdUnderPower
                    ? "UNDER-POWER"
                    : !pdPass
                      ? "CHECK FAIL!"
                      : opticalSnrDb !== null
                        ? `SNR ${opticalSnrDb.toFixed(1)} dB`
                        : "OK"}
      </text>

      {/* Dark current bar (log10 1 nA..20 µA, cap 200 nA) */}
      <ThresholdBar
        x={pdBarX}
        y={145}
        width={pdBarW}
        height={10}
        label="I_dark (log 1 nA–20 µA, cap 200 nA)"
        readout={iDarkNa !== null ? `${iDarkNa.toFixed(1)} nA` : "—"}
        readoutFill={darkAlert ? "var(--alert-ink)" : "var(--graph-text)"}
        fillWidth={iDarkNa !== null ? darkFillW : null}
        fillColor={darkAlert ? "var(--legend-secondary)" : "var(--pine)"}
        thresholdX={darkCapX}
        thresholdHalved
      />
      <text x={pdBarX} y="169" fontSize="7" fill="var(--muted)">
        1 nA
      </text>
      <text
        x={darkCapX.toFixed(1)}
        y="169"
        textAnchor="middle"
        fontSize="7"
        fontWeight="700"
        fill="var(--warn-ink)"
      >
        200 nA cap
      </text>
      <text
        x={pdBarX + pdBarW}
        y="169"
        textAnchor="end"
        fontSize="7"
        fill="var(--muted)"
      >
        20 µA
      </text>

      {/* Illuminated current bar */}
      <ThresholdBar
        x={pdBarX}
        y={180}
        width={pdBarW}
        height={9}
        label="I_illum (850 nm photocurrent + dark)"
        readout={iIllumUa !== null ? `${iIllumUa.toFixed(2)} µA` : "—"}
        readoutFill={
          respAlert || snrAlert ? "var(--alert-ink)" : "var(--graph-text)"
        }
        fillWidth={iIllumUa !== null ? illumFillW : null}
        fillColor={
          darkAlert || respAlert || snrAlert
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
      />
      <text x="358" y="205" fontSize="7.5" fill="var(--muted)">
        {smuParked
          ? "SMU 0.0 V relays open · optical source shuttered"
          : pdDone && !pdPowerValid
            ? "Re-run photodiode test inside 20–150 µW linear band"
            : "Target I_dark ≤ 200 nA · R ≥ 0.40 A/W · SNR ≥ 20 dB"}
      </text>
    </>
  );

  return {
    heading:
      "Synthetic MOSFET transfer curve, gate-leakage & photodiode responsivity schematic",
    caption:
      "Displays the live MOSFET transfer curve I_D(V_GS) with V_th marker, gate-oxide leakage I_G and linear-region R_on gauges, dark vs. illuminated 850 nm photodiode current bars, and ESD/SMU compliance badges derived strictly from visible probe-station telemetry.",
    badges,
    svg,
  };
}

/* 2. Reverse-Osmosis Membrane Fouling, Salt-Rejection & UV-C Fluence ------ */

export function buildWaterRoUvTriageView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic non-potable RO membrane");
  const scopeRaw =
    bench.get("Skid isolation & non-potable scope") ??
    "NOT VERIFIED (isolation valves & non-potable scope pending)";

  const isolationVerified = scopeRaw.startsWith("VERIFIED");
  const skidParked = scopeRaw.startsWith("DEPRESSURIZED SAFE");
  const scopeState: BadgeState =
    isolationVerified || skidParked ? "ok" : "warn";

  const calData = readoutData(run.log, "check_conductivity_probe_cal");
  const feedData = readoutData(run.log, "scan_ro_feed_and_dp");
  const fluxData = readoutData(run.log, "run_ro_permeate_flux_test");
  const rejData = readoutData(run.log, "audit_permeate_salt_rejection");
  const uvData = readoutData(run.log, "measure_uvc_fluence_and_uvt");

  // 2-point KCl conductivity probe calibration
  const calDone = calData !== undefined;
  const calPass = calData?.cal_pass === true;
  const calErrPct = finiteNumber(calData?.max_abs_error_pct);
  const calFail = calDone && !calPass;

  // RO feed & differential pressure ΔP
  const feedDone = feedData !== undefined;
  const feedCond = finiteNumber(feedData?.feed_cond_measured_us_cm);
  const dpBar = finiteNumber(feedData?.membrane_dp_bar);
  const dpAlert = feedData?.dp_alert === true;

  // RO permeate flux
  const fluxDone = fluxData !== undefined;
  const fluxLmh = finiteNumber(fluxData?.flux_lmh);
  const feedPressureBar = finiteNumber(fluxData?.feed_pressure_bar);
  const fluxAlert = fluxData?.flux_alert === true;
  const underPressure = fluxData?.under_pressure === true;
  const overPressure = fluxData?.over_pressure === true;
  const pressureValid =
    typeof fluxData?.pressure_valid === "boolean"
      ? fluxData.pressure_valid
      : fluxDone && !underPressure && !overPressure;

  // Permeate salt rejection & conductivity
  const rejDone = rejData !== undefined;
  const permCond = finiteNumber(rejData?.permeate_cond_us_cm);
  const saltRejPct = finiteNumber(rejData?.salt_rejection_pct);
  const bypassAlert = rejData?.bypass_alert === true;
  const rejAlert = rejData?.rejection_alert === true;
  const permCondAlert = rejData?.permeate_cond_alert === true;
  const rejPass =
    typeof rejData?.rejection_pass === "boolean"
      ? rejData.rejection_pass
      : rejDone && !bypassAlert && !rejAlert && !permCondAlert;

  // 254 nm UV-C reactor transmittance & fluence
  const uvDone = uvData !== undefined;
  const uvtPct = finiteNumber(uvData?.uvt_254_pct);
  const fluenceMj = finiteNumber(uvData?.delivered_fluence_mj_cm2);
  const uvtAlert = uvData?.uvt_alert === true;
  const fluenceAlert = uvData?.fluence_alert === true;
  const underFlow = uvData?.under_flow === true;
  const overFlow = uvData?.over_flow === true;
  const flowValid =
    typeof uvData?.flow_valid === "boolean"
      ? uvData.flow_valid
      : uvDone && !underFlow && !overFlow;
  // Stage states
  const effectiveFluxAlert = pressureValid && fluxAlert;
  const effectiveFluenceAlert = flowValid && fluenceAlert;
  const uvPass = uvDone && flowValid && !uvtAlert && !fluenceAlert;

  const feedStageState: BadgeState = calFail
    ? "alert"
    : calDone && feedDone && calPass
      ? "ok"
      : "neutral";

  const roPillAlert =
    dpAlert || effectiveFluxAlert || bypassAlert || rejAlert || permCondAlert;
  const roPillWarn = !roPillAlert && fluxDone && !pressureValid;
  const roPillOk =
    !roPillAlert && !roPillWarn && feedDone && fluxDone && rejDone && rejPass;

  const roStageState: BadgeState = roPillAlert
    ? "alert"
    : roPillWarn
      ? "warn"
      : roPillOk
        ? "ok"
        : "neutral";

  const uvStageState: BadgeState = !uvDone
    ? "neutral"
    : uvtAlert || effectiveFluenceAlert
      ? "alert"
      : !flowValid
        ? "warn"
        : "ok";

  const foulingCardState: BadgeState =
    dpAlert || effectiveFluxAlert
      ? "alert"
      : fluxDone && !pressureValid
        ? "warn"
        : feedDone &&
            fluxDone &&
            !dpAlert &&
            !effectiveFluxAlert &&
            pressureValid
          ? "ok"
          : "neutral";

  const permCardState: BadgeState = !rejDone
    ? "neutral"
    : bypassAlert || rejAlert || permCondAlert
      ? "alert"
      : "ok";

  // Bottom-left gauges: ΔP (0..5.0 bar, cap 2.2) & Flux (0..45 LMH, floor 18)
  const barX = 24;
  const barW = 282;
  const dpMaxBar = 5.0;
  const dpCapX = barX + (2.2 / dpMaxBar) * barW;
  const dpFillW =
    dpBar !== null
      ? (Math.min(dpMaxBar, Math.max(0, dpBar)) / dpMaxBar) * barW
      : 0;

  const fluxMaxLmh = 45.0;
  const fluxFloorX = barX + (18.0 / fluxMaxLmh) * barW;
  const fluxFillW =
    fluxLmh !== null
      ? (Math.min(fluxMaxLmh, Math.max(0, fluxLmh)) / fluxMaxLmh) * barW
      : 0;

  // Bottom-right salt rejection gauge (80%..100%, floor 98.5%)
  const rejBarX = 338;
  const rejBarW = 278;
  const rejMinScale = 80.0;
  const rejMaxScale = 100.0;
  const rejFloorX =
    rejBarX + ((98.5 - rejMinScale) / (rejMaxScale - rejMinScale)) * rejBarW;
  const rejFillW =
    saltRejPct !== null
      ? (Math.min(
          rejMaxScale - rejMinScale,
          Math.max(0, saltRejPct - rejMinScale),
        ) /
          (rejMaxScale - rejMinScale)) *
        rejBarW
      : 0;

  // Combined badge 2: Cal, ΔP & Flux (require ALL 3 before combined PASS)
  let calRoLabel = "Cal, ΔP & Flux: pending";
  let calRoState: BadgeState = "neutral";
  if (calFail) {
    calRoLabel = `Probe Cal: DRIFT (${calErrPct !== null ? `${calErrPct.toFixed(1)}%` : ">5%"})`;
    calRoState = "alert";
  } else if (fluxDone && !pressureValid && !dpAlert) {
    calRoLabel = overPressure
      ? "RO Flux: OVER-PRESSURE (>16 bar)"
      : "RO Flux: UNDER-PRESSURE (<10 bar)";
    calRoState = "warn";
  } else if (dpAlert || effectiveFluxAlert) {
    const parts: string[] = [];
    if (dpAlert)
      parts.push(
        `ΔP ${dpBar !== null ? `${dpBar.toFixed(2)} bar` : ">2.2 bar"}`,
      );
    if (effectiveFluxAlert)
      parts.push(
        `Flux ${fluxLmh !== null ? `${fluxLmh.toFixed(1)} LMH` : "<18 LMH"}`,
      );
    if (underPressure) parts.push("UNDER-PRESSURE");
    if (overPressure) parts.push("OVER-PRESSURE");
    calRoLabel = `RO Scaling: ${parts.join(" · ")}`;
    calRoState = "alert";
  } else if (
    calDone &&
    feedDone &&
    fluxDone &&
    calPass &&
    !dpAlert &&
    !effectiveFluxAlert &&
    pressureValid
  ) {
    calRoLabel = `Cal, ΔP & Flux: PASS${fluxLmh !== null ? ` (${fluxLmh.toFixed(1)} LMH)` : ""}`;
    calRoState = "ok";
  } else if (calDone || feedDone || fluxDone) {
    const done: string[] = [];
    if (calDone && calPass) done.push("Cal: PASS");
    if (feedDone && !dpAlert) done.push("ΔP: PASS");
    if (fluxDone && !effectiveFluxAlert && pressureValid)
      done.push("Flux: PASS");
    calRoLabel = `${done.join(" · ")} · pending`;
    calRoState = "neutral";
  }

  // Badge 3: Permeate salt rejection & conductivity
  let permBadgeLabel = "Permeate Salt Rej: pending";
  if (bypassAlert || permCondAlert) {
    permBadgeLabel = `Permeate: O-RING BYPASS (${saltRejPct !== null ? `${saltRejPct.toFixed(1)}%` : "<94%"}${permCond !== null ? ` · ${permCond.toFixed(1)} µS/cm` : ""})`;
  } else if (rejAlert) {
    permBadgeLabel = `Permeate: LOW REJECTION (${saltRejPct !== null ? `${saltRejPct.toFixed(1)}%` : "<98.5%"})`;
  } else if (rejPass) {
    permBadgeLabel = `Permeate: PASS (${saltRejPct !== null ? `${saltRejPct.toFixed(2)}%` : "≥98.5%"})`;
  }

  // Badge 4: UV-C transmittance & fluence
  let uvBadgeLabel = "254 nm UV-C: pending";
  if (uvDone && !flowValid && !uvtAlert) {
    uvBadgeLabel = overFlow
      ? "UV-C: OVER-FLOW (>8 L/min)"
      : "UV-C: UNDER-FLOW (<3 L/min)";
  } else if (uvtAlert || effectiveFluenceAlert) {
    const flowSuffix = underFlow
      ? " · UNDER-FLOW"
      : overFlow
        ? " · OVER-FLOW"
        : "";
    uvBadgeLabel = `UV-C: SLEEVE FOULING (${uvtPct !== null ? `${uvtPct.toFixed(0)}% UVT` : "<75%"}${fluenceMj !== null ? ` · ${fluenceMj.toFixed(1)} mJ/cm²` : ""}${flowSuffix})`;
  } else if (uvPass) {
    uvBadgeLabel = `UV-C: PASS (${fluenceMj !== null ? `${fluenceMj.toFixed(1)} mJ/cm²` : "≥40"})`;
  }

  const badges: StatusBadge[] = [
    {
      label: skidParked
        ? "RO Skid: DEPRESSURIZED (0 bar)"
        : isolationVerified
          ? "Isolation: VERIFIED (Non-Potable)"
          : "Isolation: Unverified",
      state: scopeState,
    },
    {
      label: calRoLabel,
      state: calRoState,
    },
    {
      label: permBadgeLabel,
      state: permCardState,
    },
    {
      label: uvBadgeLabel,
      state: uvStageState,
    },
  ];

  const feedPillState: BadgeState = calFail
    ? "alert"
    : calDone
      ? "ok"
      : "neutral";
  const roPillState: BadgeState = roPillAlert
    ? "alert"
    : roPillWarn
      ? "warn"
      : roPillOk
        ? "ok"
        : "neutral";
  const uvPillState: BadgeState =
    uvtAlert || effectiveFluenceAlert
      ? "alert"
      : uvDone && !flowValid
        ? "warn"
        : uvPass
          ? "ok"
          : "neutral";

  const svg = (
    <>
      <desc>
        {`3-stage lab-utility RO/DI/UV water treatment flowsheet (Feed Tank, RO Membrane Skid with differential pressure and LMH flux gauges, 254 nm UV-C Reactor with fluence gauge, and Type-I/II permeate salt-rejection bar). ${badges.map((b) => b.label).join(". ")}.`}
      </desc>
      {/* Theme-adaptive backdrop */}
      <rect
        x="1"
        y="1"
        width="638"
        height="218"
        rx="8"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />

      {/* Top card: 3-Stage RO/UV Lab-Utility Flowsheet */}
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
        3-Stage Lab-Utility Flowsheet (Feed Tank → RO Skid → 254 nm UV-C)
      </text>
      <text
        x="616"
        y="24"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(scopeState)}
      >
        {skidParked
          ? "DEPRESSURIZED 0.0 BAR · HOLD TAG"
          : isolationVerified
            ? "NON-POTABLE BYPASS ISOLATED"
            : "VERIFY ISOLATION FIRST"}
      </text>

      {/* Stage 1: Feed Tank & KCl Probe */}
      <FlowsheetStage
        x={24}
        width={154}
        title="1. Feed Tank & Probe"
        metricText={
          feedCond !== null
            ? `Feed: ${feedCond.toFixed(0)} µS/cm`
            : "Feed: pending"
        }
        stageState={feedStageState}
        pillState={feedPillState}
        pillText={
          calFail
            ? `CAL DRIFT (${calErrPct !== null ? `${calErrPct.toFixed(1)}%` : ">5%"})`
            : calDone
              ? "2-pt KCl Cal PASS"
              : "KCl cal pending"
        }
      />

      {/* Arrow 1: Feed -> RO */}
      <line
        x1="184"
        y1="68"
        x2="210"
        y2="68"
        stroke={isolationVerified ? "var(--pine)" : "var(--graph-border)"}
        strokeWidth="2.2"
      />
      <polygon
        points="212,68 204,63 204,73"
        fill={isolationVerified ? "var(--pine)" : "var(--graph-border)"}
      />

      {/* Stage 2: RO Membrane Skid */}
      <FlowsheetStage
        x={216}
        width={184}
        title="2. Spiral-Wound RO Skid"
        metricText={
          dpBar !== null
            ? `ΔP ${dpBar.toFixed(2)} bar${fluxLmh !== null ? ` · ${fluxLmh.toFixed(1)} LMH` : ""}`
            : "ΔP & flux pending"
        }
        stageState={roStageState}
        pillState={roPillState}
        pillText={
          bypassAlert
            ? "O-RING PERMEATE BYPASS!"
            : dpAlert || effectiveFluxAlert
              ? "SCALING / FLUX DROP!"
              : rejAlert || permCondAlert
                ? "LOW SALT REJECTION!"
                : overPressure
                  ? "OVER-PRESSURE (>16 bar)"
                  : underPressure
                    ? "UNDER-PRESSURE (<10 bar)"
                    : roPillOk
                      ? `RO PASS (${feedPressureBar !== null ? `${feedPressureBar.toFixed(0)} bar` : "OK"})`
                      : "RO pressure/flux pending"
        }
      />

      {/* Arrow 2: RO -> UV-C */}
      <line
        x1="406"
        y1="68"
        x2="432"
        y2="68"
        stroke={isolationVerified ? "var(--pine)" : "var(--graph-border)"}
        strokeWidth="2.2"
      />
      <polygon
        points="434,68 426,63 426,73"
        fill={isolationVerified ? "var(--pine)" : "var(--graph-border)"}
      />

      {/* Stage 3: 254 nm UV-C Reactor */}
      <FlowsheetStage
        x={438}
        width={178}
        title="3. 254 nm UV-C Reactor"
        metricText={
          fluenceMj !== null && uvtPct !== null
            ? `${fluenceMj.toFixed(1)} mJ/cm² · UVT ${uvtPct.toFixed(1)}%`
            : "UV-C fluence pending"
        }
        stageState={uvStageState}
        pillState={uvPillState}
        pillText={
          uvtAlert || effectiveFluenceAlert
            ? "QUARTZ SLEEVE FOULED!"
            : overFlow
              ? "OVER-FLOW (>8 L/min)"
              : underFlow
                ? "UNDER-FLOW (<3 L/min)"
                : uvPass
                  ? "UV-C ≥ 40 mJ/cm² PASS"
                  : "Target ≥ 40 mJ/cm²"
        }
      />

      {/* Bottom-left card: RO Fouling ΔP & Permeate Flux Gauges */}
      <rect
        x="14"
        y="118"
        width="304"
        height="92"
        rx="6"
        fill={themeFill(foulingCardState)}
        stroke={adaptiveThemeStroke(foulingCardState)}
        strokeWidth="1.4"
      />
      <text
        x="24"
        y="132"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        RO Vessel ΔP &amp; Normalized Permeate Flux
      </text>

      {/* ΔP gauge (cap 2.2 bar) */}
      <ThresholdBar
        x={barX}
        y={147}
        width={barW}
        label="Membrane ΔP (cap 2.2 bar)"
        readout={
          dpBar !== null
            ? `${dpBar.toFixed(2)} bar${dpAlert ? " SCALED!" : ""}`
            : "—"
        }
        readoutFill={dpAlert ? "var(--alert-ink)" : "var(--graph-text)"}
        fillWidth={dpBar !== null ? dpFillW : null}
        fillColor={dpAlert ? "var(--legend-secondary)" : "var(--pine)"}
        thresholdX={dpCapX}
      />

      {/* Flux gauge (floor 18 LMH) */}
      <ThresholdBar
        x={barX}
        y={180}
        width={barW}
        label="Permeate Flux (floor 18 LMH)"
        readout={
          fluxLmh !== null
            ? `${fluxLmh.toFixed(1)} LMH${effectiveFluxAlert ? " LOW!" : overPressure ? " OVER-P" : underPressure ? " UNDER-P" : ""}`
            : "—"
        }
        readoutFill={
          effectiveFluxAlert
            ? "var(--alert-ink)"
            : fluxDone && !pressureValid
              ? "var(--warn-ink)"
              : "var(--graph-text)"
        }
        fillWidth={fluxLmh !== null ? fluxFillW : null}
        fillColor={
          effectiveFluxAlert
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
        thresholdX={fluxFloorX}
      />

      {/* Bottom-right card: Type-I/II Permeate Salt-Rejection Bar & Conductivity */}
      <rect
        x="328"
        y="118"
        width="298"
        height="92"
        rx="6"
        fill={themeFill(permCardState)}
        stroke={adaptiveThemeStroke(permCardState)}
        strokeWidth="1.4"
      />
      <text
        x="338"
        y="132"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Type-I/II Permeate Salt Rejection &amp; Cond.
      </text>
      <text
        x="616"
        y="132"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(permCardState)}
      >
        {!rejDone
          ? "pending"
          : bypassAlert
            ? "BYPASS!"
            : rejPass
              ? "REJ PASS"
              : "LOW REJ"}
      </text>

      {/* Salt rejection bar (80%..100%, floor 98.5%) */}
      <rect
        x={rejBarX}
        y="142"
        width={rejBarW}
        height="18"
        rx="3"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1"
      />
      {saltRejPct !== null && (
        <rect
          x={rejBarX}
          y="143"
          width={Math.max(4, rejFillW).toFixed(1)}
          height="16"
          rx="2"
          fill={rejPass ? "var(--pine)" : "var(--legend-secondary)"}
        />
      )}
      <line
        x1={rejFloorX.toFixed(1)}
        y1="137"
        x2={rejFloorX.toFixed(1)}
        y2="165"
        stroke="var(--paper)"
        strokeWidth="3.2"
      />
      <line
        x1={rejFloorX.toFixed(1)}
        y1="137"
        x2={rejFloorX.toFixed(1)}
        y2="165"
        stroke="var(--warn-ink)"
        strokeWidth="1.6"
        strokeDasharray="3 2"
      />
      <text x={rejBarX} y="173" fontSize="8" fill="var(--muted)">
        80%
      </text>
      <text
        x={(rejFloorX - 6).toFixed(1)}
        y="173"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill="var(--warn-ink)"
      >
        98.5% min
      </text>
      <text x="616" y="173" textAnchor="end" fontSize="8" fill="var(--muted)">
        100%
      </text>

      <text
        x="338"
        y="191"
        fontSize="10"
        fontWeight="700"
        fill={themeInk(permCardState)}
      >
        {saltRejPct !== null && permCond !== null
          ? `Rej ${saltRejPct.toFixed(2)}% · Permeate ${permCond.toFixed(1)} µS/cm`
          : "Salt rejection & permeate: pending"}
      </text>
      <text x="338" y="203" fontSize="8" fill="var(--muted)">
        {skidParked
          ? "RO vessel 0.0 bar · UV lamp shuttered in safe standby"
          : "Limit: permeate ≤ 30 µS/cm · rejection ≥ 98.5%"}
      </text>
    </>
  );

  return {
    heading:
      "Synthetic 3-stage RO membrane, UV-C reactor & permeate conductivity schematic",
    caption:
      "Displays the 3-stage lab-utility flowsheet (Feed Tank & KCl probe → RO Membrane Skid with ΔP & LMH flux gauges → 254 nm UV-C Reactor with fluence & UVT readout → Type-I/II Permeate salt-rejection bar and conductivity) derived strictly from visible skid telemetry.",
    badges,
    svg,
  };
}
