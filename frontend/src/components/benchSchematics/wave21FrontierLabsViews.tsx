import type { BenchRun } from "../../types";
import { ThresholdBar } from "./primitives";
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

type HistogramBin = {
  bin_idx: number;
  pe_decade: number;
  count: number;
};

type ScatterPoint = {
  fsc_a: number;
  fsc_h: number;
  fitc_log: number;
  pe_log: number;
};

type WorkingCurvePoint = {
  dose_mj_cm2: number;
  cure_depth_um: number;
};

type RtosTraceBin = {
  slot_ms: number;
  response_us: number;
  isr_us: number;
};

/* 1. Flow Cytometry & FACS Compensation, Doublet Gating & Fluidics -------- */

export function buildFlowCytometryFacsView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic flow cytometry & FACS");
  const scopeRaw =
    bench.get("FACS containment, laser & scope") ??
    "NOT VERIFIED (aerosol containment, laser interlock & non-operational scope pending)";

  const scopeVerified = scopeRaw.startsWith("VERIFIED");
  const benchParked = scopeRaw.startsWith("PARKED SAFE");
  const scopeState: BadgeState = scopeVerified || benchParked ? "ok" : "warn";

  const sheathData = readoutData(
    run.log,
    "check_sheath_fluidics_and_time_trace",
  );
  const beadData = readoutData(run.log, "run_cst_bead_qc_check");
  const compData = readoutData(run.log, "run_single_stain_compensation_sweep");
  const acqData = readoutData(run.log, "acquire_gated_sample_events");
  const auditData = readoutData(run.log, "audit_time_channel_and_gate_yield");

  // Sheath fluidics
  const sheathDone = sheathData !== undefined;
  const sheathCvPct = finiteNumber(sheathData?.sheath_cv_pct);
  const bubbleBursts = finiteNumber(sheathData?.bubble_bursts);
  const sheathAlert = sheathData?.sheath_alert === true;
  const sheathPass =
    typeof sheathData?.sheath_pass === "boolean"
      ? sheathData.sheath_pass
      : sheathDone && !sheathAlert;

  // CS&T bead & PMT QC
  const beadDone = beadData !== undefined;
  const beadCvPct = finiteNumber(beadData?.bead_cv_pct);
  const pmtSatPct = finiteNumber(beadData?.pmt_saturation_pct);
  const pmtSatAlert = beadData?.pmt_sat_alert === true;
  const beadCvAlert = beadData?.bead_cv_alert === true;
  const overVolt = beadData?.over_voltage === true;
  const underVolt = beadData?.under_voltage === true;
  const voltValid =
    typeof beadData?.voltage_valid === "boolean"
      ? beadData.voltage_valid
      : beadDone && !overVolt && !underVolt;
  const effectivePmtAlert = voltValid && (pmtSatAlert || beadCvAlert);
  const beadPass =
    typeof beadData?.bead_qc_pass === "boolean"
      ? beadData.bead_qc_pass
      : beadDone && voltValid && !pmtSatAlert && !beadCvAlert;

  // Single-stain FITC->PE compensation
  const compDone = compData !== undefined;
  const peMedianMfi = finiteNumber(compData?.compensated_pe_median_mfi);
  const residualPct = finiteNumber(compData?.spillover_residual_pct);
  const spilloverAlert = compData?.spillover_alert === true;
  const overComp = compData?.over_comp === true;
  const underComp = compData?.under_comp === true;
  const compValid =
    typeof compData?.comp_valid === "boolean"
      ? compData.comp_valid
      : compDone && !overComp && !underComp;
  const effectiveCompAlert = compValid && spilloverAlert;
  const compPass =
    typeof compData?.comp_pass === "boolean"
      ? compData.comp_pass
      : compDone && compValid && !spilloverAlert;

  const histogramBins: HistogramBin[] | null = Array.isArray(
    compData?.histogram_bins,
  )
    ? compData.histogram_bins
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const binIdx = finiteNumber(rec.bin_idx);
          const peDecade = finiteNumber(rec.pe_decade);
          const count = finiteNumber(rec.count);
          if (binIdx === null || peDecade === null || count === null) {
            return null;
          }
          return { bin_idx: binIdx, pe_decade: peDecade, count };
        })
        .filter((pt): pt is HistogramBin => pt !== null && pt.count >= 0)
    : null;

  // Gated sample acquisition
  const acqDone = acqData !== undefined;
  const singletPurityPct = finiteNumber(acqData?.singlet_purity_pct);
  const doubletFracPct = finiteNumber(acqData?.doublet_fraction_pct);
  const targetGateCount = finiteNumber(acqData?.target_gate_count);
  const doubletAlert = acqData?.doublet_alert === true;
  const falseDpAlert = acqData?.false_dp_alert === true;
  const falseDpPct = finiteNumber(acqData?.false_double_pos_pct);
  const overFlow = acqData?.over_flow === true;
  const underFlow = acqData?.under_flow === true;
  const flowValid =
    typeof acqData?.flow_valid === "boolean"
      ? acqData.flow_valid
      : acqDone && !overFlow && !underFlow;
  const effectiveDoubletAlert = flowValid && doubletAlert;
  const effectiveFalseDpAlert = flowValid && falseDpAlert;
  const acqPass =
    typeof acqData?.acquire_pass === "boolean"
      ? acqData.acquire_pass
      : acqDone && flowValid && !doubletAlert && !falseDpAlert;

  const scatterPoints: ScatterPoint[] | null = Array.isArray(
    acqData?.scatter_points,
  )
    ? acqData.scatter_points
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const fscA = finiteNumber(rec.fsc_a);
          const fscH = finiteNumber(rec.fsc_h);
          const fitcLog = finiteNumber(rec.fitc_log);
          const peLog = finiteNumber(rec.pe_log);
          if (
            fscA === null ||
            fscH === null ||
            fitcLog === null ||
            peLog === null
          ) {
            return null;
          }
          return {
            fsc_a: fscA,
            fsc_h: fscH,
            fitc_log: fitcLog,
            pe_log: peLog,
          };
        })
        .filter((pt): pt is ScatterPoint => pt !== null)
    : null;

  // Time-channel & yield audit
  const auditDone = auditData !== undefined;
  const timeGateCvPct = finiteNumber(auditData?.time_gate_cv_pct);
  const yieldRecoveryPct = finiteNumber(auditData?.yield_recovery_pct);
  const timeAuditAlert = auditData?.time_audit_alert === true;
  const clippedAuditAlert = auditData?.clipped_audit_alert === true;
  const auditPass =
    typeof auditData?.audit_pass === "boolean"
      ? auditData.audit_pass
      : auditDone && !timeAuditAlert && !clippedAuditAlert;

  // Card states
  const plotCardState: BadgeState =
    (compDone && !compValid) || (acqDone && !flowValid)
      ? "warn"
      : effectiveCompAlert || effectiveDoubletAlert || effectiveFalseDpAlert
        ? "alert"
        : compPass && acqPass
          ? "ok"
          : "neutral";

  const fluidPmtCardState: BadgeState =
    beadDone && !voltValid
      ? "warn"
      : sheathAlert || effectivePmtAlert || clippedAuditAlert
        ? "alert"
        : sheathPass && beadPass
          ? "ok"
          : "neutral";

  const gateCardState: BadgeState =
    acqDone && !flowValid
      ? "warn"
      : effectiveDoubletAlert || effectiveFalseDpAlert || timeAuditAlert
        ? "alert"
        : acqPass && auditPass
          ? "ok"
          : "neutral";

  // Left card dual plots
  const plotX = 46;
  const plotW = 280;

  // Top subplot: PE compensation histogram (1.0..5.0 log10 decade)
  const histY = 32;
  const histH = 66;
  const hx = (dec: number) =>
    plotX + ((Math.min(5.0, Math.max(1.0, dec)) - 1.0) / 4.0) * plotW;
  const peCapDecade = Math.log10(180.0);
  const peCapX = hx(peCapDecade);
  const maxHistCount =
    histogramBins && histogramBins.length > 0
      ? Math.max(100, ...histogramBins.map((b) => b.count))
      : 900;

  // Bottom subplot: FSC-A (70..235) vs FSC-H (40..245) singlet diagonal
  const scY = 124;
  const scH = 68;
  const sx = (fscA: number) =>
    plotX + ((Math.min(235, Math.max(70, fscA)) - 70) / 165) * plotW;
  const sy = (fscH: number) =>
    scY + scH - ((Math.min(245, Math.max(40, fscH)) - 40) / 205) * scH;

  // Right threshold bars
  const barX = 358;
  const barW = 258;
  const sheathMax = 14.0;
  const sheathCapX = barX + (2.0 / sheathMax) * barW;
  const sheathFillW =
    sheathCvPct !== null
      ? (Math.min(sheathMax, Math.max(0, sheathCvPct)) / sheathMax) * barW
      : 0;

  const satMax = 40.0;
  const satCapX = barX + (1.5 / satMax) * barW;
  const satFillW =
    pmtSatPct !== null
      ? (Math.min(satMax, Math.max(0, pmtSatPct)) / satMax) * barW
      : 0;

  const doubletMax = 45.0;
  const doubletCapX = barX + (8.0 / doubletMax) * barW;
  const doubletFillW =
    doubletFracPct !== null
      ? (Math.min(doubletMax, Math.max(0, doubletFracPct)) / doubletMax) * barW
      : 0;

  // Badges (out-of-window warnings gated ahead of fault attribution)
  let sheathLabel = "Sheath & Time: pending";
  let sheathBadgeState: BadgeState = "neutral";
  if (sheathAlert || timeAuditAlert) {
    sheathLabel = `Sheath: MICROBUBBLE DRIFT (${sheathCvPct !== null ? `CV ${sheathCvPct.toFixed(1)}%` : ">2%"}${bubbleBursts !== null ? ` · ${bubbleBursts} bursts` : ""})`;
    sheathBadgeState = "alert";
  } else if (sheathDone && auditDone && sheathPass && !timeAuditAlert) {
    sheathLabel = `Sheath & Time: PASS${sheathCvPct !== null ? ` (${sheathCvPct.toFixed(2)}%)` : ""}`;
    sheathBadgeState = "ok";
  } else if (sheathDone && sheathPass) {
    sheathLabel = "Sheath: PASS · Time Audit: pending";
    sheathBadgeState = "neutral";
  }

  let pmtCompLabel = "PMT & Comp: pending";
  let pmtCompState: BadgeState = "neutral";
  if (beadDone && !voltValid) {
    pmtCompLabel = overVolt
      ? "PMT Voltage: OVER-VOLTAGE (>620 V)"
      : "PMT Voltage: UNDER-VOLTAGE (<400 V)";
    pmtCompState = "warn";
  } else if (compDone && !compValid) {
    pmtCompLabel = overComp
      ? "Comp Probe: OVER-COMPENSATED (>30%)"
      : "Comp Probe: UNDER-COMPENSATED (<15%)";
    pmtCompState = "warn";
  } else if (effectivePmtAlert || clippedAuditAlert) {
    pmtCompLabel = `PMT: DETECTOR SATURATION (${pmtSatPct !== null ? `${pmtSatPct.toFixed(1)}% sat` : ">1.5%"}${beadCvPct !== null ? ` · CV ${beadCvPct.toFixed(1)}%` : ""})`;
    pmtCompState = "alert";
  } else if (effectiveCompAlert) {
    pmtCompLabel = `Comp: FITC→PE SPILLOVER (${peMedianMfi !== null ? `${peMedianMfi.toFixed(0)} MFI` : ">180"}${residualPct !== null ? ` · ${residualPct.toFixed(1)}%` : ""})`;
    pmtCompState = "alert";
  } else if (beadDone && compDone && beadPass && compPass) {
    pmtCompLabel = `PMT & Comp: PASS${peMedianMfi !== null ? ` (${peMedianMfi.toFixed(0)} MFI)` : ""}`;
    pmtCompState = "ok";
  } else if (beadDone && beadPass) {
    pmtCompLabel = "Bead QC: PASS · Comp: pending";
    pmtCompState = "neutral";
  }

  let gateLabel = "Singlet Gate: pending";
  let gateBadgeState: BadgeState = "neutral";
  if (acqDone && !flowValid) {
    gateLabel = overFlow
      ? "Sample Flow: OVER-FLOW (>35 µL/min)"
      : "Sample Flow: UNDER-FLOW (<10 µL/min)";
    gateBadgeState = "warn";
  } else if (effectiveDoubletAlert) {
    gateLabel = `Gate: DOUBLET SWARM (${singletPurityPct !== null ? `${singletPurityPct.toFixed(0)}% singlets` : "<90%"}${doubletFracPct !== null ? ` · ${doubletFracPct.toFixed(0)}% dbl` : ""})`;
    gateBadgeState = "alert";
  } else if (effectiveFalseDpAlert) {
    gateLabel = `Gate: SPILLOVER FALSE DP (${falseDpPct !== null ? `${falseDpPct.toFixed(1)}% false DP` : ">3%"})`;
    gateBadgeState = "alert";
  } else if (acqPass) {
    gateLabel = `Singlet Gate: PASS${singletPurityPct !== null ? ` (${singletPurityPct.toFixed(1)}%)` : ""}`;
    gateBadgeState = "ok";
  }

  const badges: StatusBadge[] = [
    {
      label: benchParked
        ? "FACS Bench: PARKED SAFE"
        : scopeVerified
          ? "FACS Safety: VERIFIED"
          : "FACS Safety: Unverified",
      state: scopeState,
    },
    { label: sheathLabel, state: sheathBadgeState },
    { label: pmtCompLabel, state: pmtCompState },
    { label: gateLabel, state: gateBadgeState },
  ];

  const svg = (
    <>
      <desc>
        {`Flow cytometry and FACS compensation schematic displaying FITC-to-PE single-stain PE intensity histogram, FSC-A versus FSC-H singlet scatter plot, sheath fluidics CV, PMT detector saturation, and doublet fraction gauges derived strictly from visible telemetry. ${badges.map((b) => b.label).join(". ")}.`}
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

      {/* Left card: PE Compensation Histogram & FSC-A/FSC-H Singlet Scatter */}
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
        PE Spillover &amp; FSC-A/H Singlets
      </text>
      <text
        x="328"
        y="24"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(plotCardState)}
      >
        {compDone && !compValid
          ? overComp
            ? "OVER-COMP"
            : "UNDER-COMP"
          : acqDone && !flowValid
            ? overFlow
              ? "OVER-FLOW"
              : "UNDER-FLOW"
            : effectiveCompAlert
              ? "SPILLOVER!"
              : effectiveDoubletAlert
                ? "DOUBLET SWARM!"
                : peMedianMfi !== null
                  ? `PE ${peMedianMfi.toFixed(0)} MFI`
                  : "facs standby"}
      </text>

      {/* Top subplot: PE histogram */}
      <rect
        x={plotX}
        y={histY}
        width={plotW}
        height={histH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      {histogramBins && histogramBins.length > 0 ? (
        <>
          {histogramBins.map((bin) => {
            const bw = plotW / histogramBins.length - 1.5;
            const bx =
              plotX + (bin.bin_idx / histogramBins.length) * plotW + 0.8;
            const bh = Math.max(2, (bin.count / maxHistCount) * (histH - 6));
            return (
              <rect
                key={bin.bin_idx}
                x={bx.toFixed(1)}
                y={(histY + histH - bh).toFixed(1)}
                width={bw.toFixed(1)}
                height={bh.toFixed(1)}
                rx="1"
                fill={
                  effectiveCompAlert ? "var(--legend-secondary)" : "var(--pine)"
                }
              />
            );
          })}
          <line
            x1={peCapX.toFixed(1)}
            y1={histY}
            x2={peCapX.toFixed(1)}
            y2={histY + histH}
            stroke="var(--paper)"
            strokeWidth="3.2"
          />
          <line
            x1={peCapX.toFixed(1)}
            y1={histY}
            x2={peCapX.toFixed(1)}
            y2={histY + histH}
            stroke="var(--warn-ink)"
            strokeWidth="1.4"
            strokeDasharray="3 2"
          />
        </>
      ) : (
        <text
          x={plotX + plotW / 2}
          y={histY + histH / 2 + 3}
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Sweep FITC→PE compensation to plot PE histogram
        </text>
      )}
      <text
        x="42"
        y={histY + 8}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        cnt
      </text>
      <text
        x={plotX + plotW}
        y={histY + histH + 10}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        log₁₀ PE intensity (cap 180 MFI dashed)
      </text>

      {/* Bottom subplot: FSC-A vs FSC-H scatter */}
      <text
        x={plotX}
        y={scY - 4}
        fontSize="8"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        FSC-A vs FSC-H Singlet Diagonal
      </text>
      <rect
        x={plotX}
        y={scY}
        width={plotW}
        height={scH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      {scatterPoints && scatterPoints.length > 0 ? (
        <>
          <line
            x1={sx(75).toFixed(1)}
            y1={sy(75).toFixed(1)}
            x2={sx(225).toFixed(1)}
            y2={sy(225).toFixed(1)}
            stroke="var(--paper)"
            strokeWidth="3.2"
          />
          <line
            x1={sx(75).toFixed(1)}
            y1={sy(75).toFixed(1)}
            x2={sx(225).toFixed(1)}
            y2={sy(225).toFixed(1)}
            stroke="var(--warn-ink)"
            strokeWidth="1.4"
            strokeDasharray="3 2"
          />
          {scatterPoints.map((pt, idx) => {
            const isDoublet = pt.fsc_a - pt.fsc_h > 25;
            return (
              <circle
                key={idx}
                cx={sx(pt.fsc_a).toFixed(1)}
                cy={sy(pt.fsc_h).toFixed(1)}
                r="2.4"
                fill={
                  isDoublet
                    ? "var(--legend-secondary)"
                    : "var(--legend-tertiary)"
                }
              />
            );
          })}
        </>
      ) : (
        <text
          x={plotX + plotW / 2}
          y={scY + scH / 2 + 3}
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Acquire sample events to plot FSC-A/FSC-H
        </text>
      )}
      <text
        x="42"
        y={scY + 8}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        H+
      </text>
      <text
        x="42"
        y={scY + scH}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        H−
      </text>
      <text
        x={plotX + plotW}
        y={scY + scH + 11}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        {targetGateCount !== null
          ? `Target gate: ${targetGateCount} events`
          : "FSC-A pulse area"}
      </text>

      {/* Top-right card: Sheath Fluidics & PMT QC */}
      <rect
        x="348"
        y="10"
        width="278"
        height="98"
        rx="6"
        fill={themeFill(fluidPmtCardState)}
        stroke={adaptiveThemeStroke(fluidPmtCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="24"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Sheath Fluidics &amp; PMT QC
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
          ? "LASERS OFF"
          : scopeVerified
            ? "FACS ARMED"
            : "VERIFY SCOPE"}
      </text>

      <ThresholdBar
        x={barX}
        y={41}
        width={barW}
        height={11}
        label="Sheath CV (cap 2.0%)"
        readout={
          sheathCvPct !== null
            ? `${sheathCvPct.toFixed(2)}%${sheathAlert ? " DRIFT!" : ""}`
            : "pending"
        }
        readoutFill={sheathAlert ? "var(--alert-ink)" : "var(--graph-text)"}
        fillWidth={sheathCvPct !== null ? sheathFillW : null}
        fillColor={sheathAlert ? "var(--legend-secondary)" : "var(--pine)"}
        thresholdX={sheathCapX}
      />

      <ThresholdBar
        x={barX}
        y={75}
        width={barW}
        height={11}
        label="PMT Saturation (cap 1.5%)"
        readout={
          pmtSatPct !== null
            ? `${pmtSatPct.toFixed(2)}%${beadDone && !voltValid ? (overVolt ? " OVER-V" : " UNDER-V") : effectivePmtAlert ? " CLIPPED!" : ""}`
            : "pending"
        }
        readoutFill={
          beadDone && !voltValid
            ? "var(--warn-ink)"
            : effectivePmtAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={pmtSatPct !== null ? satFillW : null}
        fillColor={
          effectivePmtAlert
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
        thresholdX={satCapX}
      />

      {/* Bottom-right card: Singlet Doublets & Time Audit */}
      <rect
        x="348"
        y="114"
        width="278"
        height="96"
        rx="6"
        fill={themeFill(gateCardState)}
        stroke={adaptiveThemeStroke(gateCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="128"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Singlet Doublets &amp; Time Audit
      </text>
      <text
        x="616"
        y="128"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(gateCardState)}
      >
        {acqDone && !flowValid
          ? overFlow
            ? "OVER-FLOW"
            : "UNDER-FLOW"
          : effectiveDoubletAlert
            ? "DOUBLETS!"
            : effectiveFalseDpAlert
              ? "SPILLOVER FALSE DP"
              : timeAuditAlert
                ? "TIME DRIFT!"
                : acqPass && auditPass
                  ? "GATING OK"
                  : "pending"}
      </text>

      <ThresholdBar
        x={barX}
        y={145}
        width={barW}
        height={11}
        label="Doublet Fraction (cap 8%)"
        readout={
          doubletFracPct !== null
            ? `${doubletFracPct.toFixed(1)}%${acqDone && !flowValid ? (overFlow ? " OVER-FLOW" : " UNDER-FLOW") : effectiveDoubletAlert ? " SWARM!" : ""}`
            : "—"
        }
        readoutFill={
          acqDone && !flowValid
            ? "var(--warn-ink)"
            : effectiveDoubletAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={doubletFracPct !== null ? doubletFillW : null}
        fillColor={
          effectiveDoubletAlert ? "var(--legend-secondary)" : "var(--pine)"
        }
        thresholdX={doubletCapX}
      />

      <text
        x="358"
        y="186"
        fontSize="9.2"
        fontWeight="700"
        fill={themeInk(gateCardState)}
      >
        {`${timeGateCvPct !== null ? `Time CV ${timeGateCvPct.toFixed(1)}%` : "Time CV pending"} · ${yieldRecoveryPct !== null ? `Yield ${yieldRecoveryPct.toFixed(0)}%` : "Yield pending"}`}
      </text>
      <text x="358" y="201" fontSize="7.8" fill="var(--muted)">
        {benchParked
          ? "Fluidics flushed · 488 nm laser shuttered · PMT HV OFF"
          : "Targets: CV ≤ 2% · Sat ≤ 1.5% · Singlets ≥ 90%"}
      </text>
    </>
  );

  return {
    heading:
      "Synthetic flow cytometry FACS compensation, gating & fluidics schematic",
    caption:
      "Displays live single-stain FITC→PE intensity histogram, FSC-A vs FSC-H singlet scatter diagonal, sheath CV, PMT saturation, and doublet/time-channel gauges derived strictly from visible telemetry.",
    badges,
    svg,
  };
}

/* 2. Hydrogel DLP Bioprinter Cure-Depth, Working Curve & Shear Triage ----- */

export function buildHydrogelDlpBioprinterView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic hydrogel DLP bioprinter");
  const scopeRaw =
    bench.get("405 nm UV interlock & biofab scope") ??
    "NOT VERIFIED (405 nm UV safety interlock & non-operational scope pending)";

  const scopeVerified = scopeRaw.startsWith("VERIFIED");
  const benchParked = scopeRaw.startsWith("PARKED SAFE");
  const scopeState: BadgeState = scopeVerified || benchParked ? "ok" : "warn";

  const irrData = readoutData(run.log, "measure_dlp_uv_irradiance");
  const wcData = readoutData(run.log, "run_working_curve_cure_sweep");
  const patData = readoutData(run.log, "inspect_perfusable_channel_patency");
  const shearData = readoutData(run.log, "measure_nozzle_shear_viability");
  const oxData = readoutData(run.log, "audit_surface_oxygen_inhibition");

  // Irradiance
  const irrDone = irrData !== undefined;
  const uvIrrMw = finiteNumber(irrData?.uv_irradiance_mw_cm2);
  const irrAlert = irrData?.irradiance_alert === true;
  const irrPass =
    typeof irrData?.irradiance_pass === "boolean"
      ? irrData.irradiance_pass
      : irrDone && !irrAlert;

  // Working curve
  const wcDone = wcData !== undefined;
  const deliveredDose = finiteNumber(wcData?.delivered_dose_mj_cm2);
  const dpUm = finiteNumber(wcData?.dp_um);
  const ecMj = finiteNumber(wcData?.ec_mj_cm2);
  const cureDepthUm = finiteNumber(wcData?.cure_depth_um);
  const overcureAlert = wcData?.overcure_alert === true;
  const undercureAlert = wcData?.undercure_alert === true;
  const overExp = wcData?.over_exposure === true;
  const underExp = wcData?.under_exposure === true;
  const expValid =
    typeof wcData?.exposure_valid === "boolean"
      ? wcData.exposure_valid
      : wcDone && !overExp && !underExp;
  const effectiveOvercure = expValid && overcureAlert;
  const effectiveUndercure = expValid && undercureAlert;
  const wcPass =
    typeof wcData?.working_curve_pass === "boolean"
      ? wcData.working_curve_pass
      : wcDone && expValid && !overcureAlert && !undercureAlert;

  const workingCurve: WorkingCurvePoint[] | null = Array.isArray(
    wcData?.working_curve_points,
  )
    ? wcData.working_curve_points
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const dose = finiteNumber(rec.dose_mj_cm2);
          const cd = finiteNumber(rec.cure_depth_um);
          if (dose === null || cd === null) return null;
          return { dose_mj_cm2: dose, cure_depth_um: cd };
        })
        .filter(
          (pt): pt is WorkingCurvePoint => pt !== null && pt.dose_mj_cm2 >= 0,
        )
    : null;

  // Perfusable channel patency
  const patDone = patData !== undefined;
  const patencyPct = finiteNumber(patData?.channel_patency_pct);
  const adhesionPct = finiteNumber(patData?.interlayer_adhesion_pct);
  const occlusionAlert = patData?.occlusion_alert === true;
  const delaminationAlert = patData?.delamination_alert === true;
  const patPass =
    typeof patData?.patency_pass === "boolean"
      ? patData.patency_pass
      : patDone && !occlusionAlert && !delaminationAlert;

  // Nozzle shear & viability
  const shearDone = shearData !== undefined;
  const wallShearPa = finiteNumber(shearData?.wall_shear_pa);
  const viabilityPct = finiteNumber(shearData?.viability_pct);
  const shearAlert = shearData?.shear_alert === true;
  const overFlow = shearData?.over_flow === true;
  const underFlow = shearData?.under_flow === true;
  const flowValid =
    typeof shearData?.flow_valid === "boolean"
      ? shearData.flow_valid
      : shearDone && !overFlow && !underFlow;
  const effectiveShearAlert = flowValid && shearAlert;
  const shearPass =
    typeof shearData?.shear_pass === "boolean"
      ? shearData.shear_pass
      : shearDone && flowValid && !shearAlert;

  // Surface oxygen inhibition
  const oxDone = oxData !== undefined;
  const tackIndex = finiteNumber(oxData?.surface_tack_index);
  const headspaceO2Pct = finiteNumber(oxData?.headspace_o2_pct);
  const tackAlert = oxData?.tack_alert === true;
  const overPurge = oxData?.over_purge === true;
  const underPurge = oxData?.under_purge === true;
  const purgeValid =
    typeof oxData?.purge_valid === "boolean"
      ? oxData.purge_valid
      : oxDone && !overPurge && !underPurge;
  const effectiveTackAlert = purgeValid && tackAlert;
  const oxPass =
    typeof oxData?.oxygen_pass === "boolean"
      ? oxData.oxygen_pass
      : oxDone && purgeValid && !tackAlert;

  // Card states
  const curveCardState: BadgeState =
    wcDone && !expValid
      ? "warn"
      : effectiveOvercure || effectiveUndercure
        ? "alert"
        : wcPass
          ? "ok"
          : "neutral";

  const opticalCardState: BadgeState =
    irrAlert || occlusionAlert || delaminationAlert
      ? "alert"
      : irrPass && patPass
        ? "ok"
        : "neutral";

  const bioinkCardState: BadgeState =
    (shearDone && !flowValid) || (oxDone && !purgeValid)
      ? "warn"
      : effectiveShearAlert || effectiveTackAlert
        ? "alert"
        : shearPass && oxPass
          ? "ok"
          : "neutral";

  // Left card: Beer-Lambert working curve Cd(E) (E: 10..130, Cd: 0..420 um)
  const plotX = 46;
  const plotY = 34;
  const plotW = 280;
  const plotH = 148;
  const cx = (dose: number) =>
    plotX + ((Math.min(130, Math.max(10, dose)) - 10) / 120) * plotW;
  const cy = (cd: number) =>
    plotY + plotH - (Math.min(420, Math.max(0, cd)) / 420) * plotH;
  const cdMinY = cy(105.0);
  const cdMaxY = cy(175.0);
  const workingCurvePolyline =
    workingCurve && workingCurve.length > 1
      ? workingCurve
          .map(
            (pt) =>
              `${cx(pt.dose_mj_cm2).toFixed(1)},${cy(pt.cure_depth_um).toFixed(1)}`,
          )
          .join(" ")
      : "";

  // Right threshold bars
  const barX = 358;
  const barW = 258;
  const irrMax = 16.0;
  const irrFloorX = barX + (9.5 / irrMax) * barW;
  const irrFillW =
    uvIrrMw !== null
      ? (Math.min(irrMax, Math.max(0, uvIrrMw)) / irrMax) * barW
      : 0;

  const patFloorX = barX + 0.85 * barW;
  const patFillW =
    patencyPct !== null
      ? (Math.min(100, Math.max(0, patencyPct)) / 100) * barW
      : 0;

  const shearMax = 400.0;
  const shearCapX = barX + (120.0 / shearMax) * barW;
  const shearFillW =
    wallShearPa !== null
      ? (Math.min(shearMax, Math.max(0, wallShearPa)) / shearMax) * barW
      : 0;

  // Badges
  let cureLabel = "UV & Cure Depth: pending";
  let cureState: BadgeState = "neutral";
  if (wcDone && !expValid) {
    cureLabel = overExp
      ? "Layer Exposure: OVER-EXPOSURE (>7 s)"
      : "Layer Exposure: UNDER-EXPOSURE (<5 s)";
    cureState = "warn";
  } else if (effectiveOvercure || occlusionAlert) {
    cureLabel = `Cure: OVERCURE OCCLUSION (${cureDepthUm !== null ? `${cureDepthUm.toFixed(0)} µm` : ">175"}${patencyPct !== null ? ` · ${patencyPct.toFixed(0)}% pat` : ""})`;
    cureState = "alert";
  } else if (effectiveUndercure || irrAlert || delaminationAlert) {
    cureLabel = `Cure: UNDEREXPOSED LOW E/Ec (${cureDepthUm !== null ? `${cureDepthUm.toFixed(0)} µm` : "<105"}${adhesionPct !== null ? ` · ${adhesionPct.toFixed(0)}% adh` : ""})`;
    cureState = "alert";
  } else if (irrDone && wcDone && patDone && irrPass && wcPass && patPass) {
    cureLabel = `UV & Cure Depth: PASS${cureDepthUm !== null ? ` (${cureDepthUm.toFixed(0)} µm)` : ""}`;
    cureState = "ok";
  } else if (irrDone && irrPass) {
    cureLabel = "UV Irradiance: PASS · Cure: pending";
    cureState = "neutral";
  }

  let shearLabel = "Nozzle Shear: pending";
  let shearBadgeState: BadgeState = "neutral";
  if (shearDone && !flowValid) {
    shearLabel = overFlow
      ? "Dispense Flow: OVER-FLOW (>14 µL/s)"
      : "Dispense Flow: UNDER-FLOW (<6 µL/s)";
    shearBadgeState = "warn";
  } else if (effectiveShearAlert) {
    shearLabel = `Nozzle: SHEAR LYSIS (${wallShearPa !== null ? `${wallShearPa.toFixed(0)} Pa` : ">120 Pa"}${viabilityPct !== null ? ` · ${viabilityPct.toFixed(0)}%` : ""})`;
    shearBadgeState = "alert";
  } else if (shearPass) {
    shearLabel = `Nozzle Shear: PASS${wallShearPa !== null ? ` (${wallShearPa.toFixed(0)} Pa)` : ""}`;
    shearBadgeState = "ok";
  }

  let oxLabel = "Surface O₂ Tack: pending";
  let oxBadgeState: BadgeState = "neutral";
  if (oxDone && !purgeValid) {
    oxLabel = overPurge
      ? "N₂ Purge: OVER-PURGE (>3 L/min)"
      : "N₂ Purge: UNDER-PURGE (<1 L/min)";
    oxBadgeState = "warn";
  } else if (effectiveTackAlert) {
    oxLabel = `Surface: O₂ INHIBITION TACK (${tackIndex !== null ? `tack ${tackIndex.toFixed(2)}` : ">0.20"}${headspaceO2Pct !== null ? ` · ${headspaceO2Pct.toFixed(1)}% O₂` : ""})`;
    oxBadgeState = "alert";
  } else if (oxPass) {
    oxLabel = `Surface O₂ Tack: PASS${tackIndex !== null ? ` (${tackIndex.toFixed(2)})` : ""}`;
    oxBadgeState = "ok";
  }

  const badges: StatusBadge[] = [
    {
      label: benchParked
        ? "DLP Printer: PARKED SAFE"
        : scopeVerified
          ? "UV Interlock: VERIFIED"
          : "UV Interlock: Unverified",
      state: scopeState,
    },
    { label: cureLabel, state: cureState },
    { label: shearLabel, state: shearBadgeState },
    { label: oxLabel, state: oxBadgeState },
  ];

  const svg = (
    <>
      <desc>
        {`Hydrogel DLP bioprinter schematic showing the Beer-Lambert Jacobs working curve Cd versus UV dose E with 105 to 175 micrometer target weld band, 405 nm UV irradiance, 300 micrometer channel patency, nozzle wall shear stress, and oxygen-inhibition surface tack derived strictly from visible telemetry. ${badges.map((b) => b.label).join(". ")}.`}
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

      {/* Left card: Beer-Lambert Working Curve Cd(E) */}
      <rect
        x="14"
        y="10"
        width="324"
        height="200"
        rx="6"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(curveCardState)}
        strokeWidth="1.4"
      />
      <text
        x="24"
        y="24"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Beer-Lambert Working Curve Cd(E)
      </text>
      <text
        x="328"
        y="24"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(curveCardState)}
      >
        {wcDone && !expValid
          ? overExp
            ? "OVER-EXPOSURE"
            : "UNDER-EXPOSURE"
          : effectiveOvercure
            ? "OVERCURE!"
            : effectiveUndercure
              ? "UNDERCURE!"
              : dpUm !== null && ecMj !== null
                ? `Dp ${dpUm.toFixed(0)} · Ec ${ecMj.toFixed(1)}`
                : "dlp standby"}
      </text>

      <rect
        x={plotX}
        y={plotY}
        width={plotW}
        height={plotH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      {/* Upper channel-occlusion cap 175 um */}
      <line
        x1={plotX}
        y1={cdMaxY.toFixed(1)}
        x2={plotX + plotW}
        y2={cdMaxY.toFixed(1)}
        stroke="var(--paper)"
        strokeWidth="3.2"
      />
      <line
        x1={plotX}
        y1={cdMaxY.toFixed(1)}
        x2={plotX + plotW}
        y2={cdMaxY.toFixed(1)}
        stroke="var(--warn-ink)"
        strokeWidth="1.4"
        strokeDasharray="3 2"
      />
      {/* Lower interlayer weld floor 105 um */}
      <line
        x1={plotX}
        y1={cdMinY.toFixed(1)}
        x2={plotX + plotW}
        y2={cdMinY.toFixed(1)}
        stroke="var(--paper)"
        strokeWidth="3.2"
      />
      <line
        x1={plotX}
        y1={cdMinY.toFixed(1)}
        x2={plotX + plotW}
        y2={cdMinY.toFixed(1)}
        stroke="var(--warn-ink)"
        strokeWidth="1.4"
        strokeDasharray="3 2"
      />

      <text
        x="42"
        y={plotY + 8}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        420
      </text>
      <text
        x="42"
        y={cdMaxY + 3}
        textAnchor="end"
        fontSize="7.5"
        fontWeight="700"
        fill="var(--warn-ink)"
      >
        175
      </text>
      <text
        x="42"
        y={cdMinY + 3}
        textAnchor="end"
        fontSize="7.5"
        fontWeight="700"
        fill="var(--warn-ink)"
      >
        105
      </text>
      <text
        x="42"
        y={plotY + plotH}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        0 µm
      </text>

      {workingCurve && workingCurve.length > 1 ? (
        <>
          <polyline
            points={workingCurvePolyline}
            fill="none"
            stroke={
              effectiveOvercure || effectiveUndercure
                ? "var(--legend-secondary)"
                : "var(--pine)"
            }
            strokeWidth="2"
          />
          {deliveredDose !== null && cureDepthUm !== null && (
            <circle
              cx={cx(deliveredDose).toFixed(1)}
              cy={cy(cureDepthUm).toFixed(1)}
              r="3.8"
              fill={
                effectiveOvercure || effectiveUndercure
                  ? "var(--legend-secondary)"
                  : "var(--legend-tertiary)"
              }
              stroke="var(--paper)"
              strokeWidth="1.2"
            />
          )}
        </>
      ) : (
        <text
          x={plotX + plotW / 2}
          y={plotY + plotH / 2 + 3}
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Sweep Beer-Lambert working curve to plot Cd(E)
        </text>
      )}
      <text
        x={plotX + plotW}
        y={plotY + plotH + 14}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        {deliveredDose !== null && cureDepthUm !== null
          ? `Dose ${deliveredDose.toFixed(1)} mJ/cm² → Cd ${cureDepthUm.toFixed(1)} µm`
          : "UV Exposure Dose E (10 – 130 mJ/cm²)"}
      </text>

      {/* Top-right card: 405 nm UV Irradiance & Microchannel Patency */}
      <rect
        x="348"
        y="10"
        width="278"
        height="98"
        rx="6"
        fill={themeFill(opticalCardState)}
        stroke={adaptiveThemeStroke(opticalCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="24"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        405 nm UV &amp; Channel Patency
      </text>
      <text
        x="616"
        y="24"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(scopeState)}
      >
        {benchParked ? "UV LED OFF" : scopeVerified ? "UV ARMED" : "VERIFY UV"}
      </text>

      <ThresholdBar
        x={barX}
        y={41}
        width={barW}
        height={11}
        label="UV Irradiance (floor 9.5)"
        readout={
          uvIrrMw !== null
            ? `${uvIrrMw.toFixed(2)} mW/cm²${irrAlert ? " LOW!" : ""}`
            : "pending"
        }
        readoutFill={irrAlert ? "var(--alert-ink)" : "var(--graph-text)"}
        fillWidth={uvIrrMw !== null ? irrFillW : null}
        fillColor={irrAlert ? "var(--legend-secondary)" : "var(--pine)"}
        thresholdX={irrFloorX}
      />

      <ThresholdBar
        x={barX}
        y={75}
        width={barW}
        height={11}
        label="Channel Patency (floor 85%)"
        readout={
          patencyPct !== null
            ? `${patencyPct.toFixed(1)}%${occlusionAlert ? " OCCLUDED!" : delaminationAlert ? " DELAM!" : ""}`
            : "pending"
        }
        readoutFill={
          occlusionAlert || delaminationAlert
            ? "var(--alert-ink)"
            : "var(--graph-text)"
        }
        fillWidth={patencyPct !== null ? patFillW : null}
        fillColor={
          occlusionAlert || delaminationAlert
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
        thresholdX={patFloorX}
      />

      {/* Bottom-right card: Nozzle Wall Shear & O2 Surface Tack */}
      <rect
        x="348"
        y="114"
        width="278"
        height="96"
        rx="6"
        fill={themeFill(bioinkCardState)}
        stroke={adaptiveThemeStroke(bioinkCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="128"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Nozzle Shear &amp; O₂ Tack
      </text>
      <text
        x="616"
        y="128"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(bioinkCardState)}
      >
        {shearDone && !flowValid
          ? overFlow
            ? "OVER-FLOW"
            : "UNDER-FLOW"
          : oxDone && !purgeValid
            ? overPurge
              ? "OVER-PURGE"
              : "UNDER-PURGE"
            : effectiveShearAlert
              ? "SHEAR LYSIS!"
              : effectiveTackAlert
                ? "O₂ TACK!"
                : shearPass && oxPass
                  ? "BIOINK OK"
                  : "pending"}
      </text>

      <ThresholdBar
        x={barX}
        y={145}
        width={barW}
        height={11}
        label="Wall Shear τw (cap 120 Pa)"
        readout={
          wallShearPa !== null
            ? `${wallShearPa.toFixed(1)} Pa${shearDone && !flowValid ? (overFlow ? " OVER-FLOW" : " UNDER-FLOW") : effectiveShearAlert ? " LYSIS!" : ""}`
            : "—"
        }
        readoutFill={
          shearDone && !flowValid
            ? "var(--warn-ink)"
            : effectiveShearAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={wallShearPa !== null ? shearFillW : null}
        fillColor={
          effectiveShearAlert ? "var(--legend-secondary)" : "var(--pine)"
        }
        thresholdX={shearCapX}
      />

      <text
        x="358"
        y="186"
        fontSize="9.2"
        fontWeight="700"
        fill={themeInk(bioinkCardState)}
      >
        {`${viabilityPct !== null ? `Viab ${viabilityPct.toFixed(0)}%` : "Viab pending"} · ${tackIndex !== null ? `Tack ${tackIndex.toFixed(2)}` : "Tack pending"} · ${headspaceO2Pct !== null ? `O₂ ${headspaceO2Pct.toFixed(1)}%` : "O₂ pending"}`}
      </text>
      <text x="358" y="201" fontSize="7.8" fill="var(--muted)">
        {benchParked
          ? "405 nm UV LED OFF · Z-stage raised · hood latched"
          : "Targets: Cd 105–175 µm · τw ≤ 120 Pa · Tack ≤ 0.20"}
      </text>
    </>
  );

  return {
    heading:
      "Synthetic hydrogel DLP working curve, channel patency & shear schematic",
    caption:
      "Displays live Beer-Lambert Jacobs working curve Cd(E), 405 nm UV irradiance, perfusable channel patency, 25G nozzle Poiseuille wall shear stress, and oxygen-inhibition tack gauges derived strictly from visible telemetry.",
    badges,
    svg,
  };
}

/* 3. RTOS Scheduling Jitter, CAN Bus Termination & Watchdog Triage -------- */

export function buildRtosCanWatchdogView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic RTOS, CAN bus & watchdog");
  const scopeRaw =
    bench.get("HIL supply, CAN isolation & scope") ??
    "NOT VERIFIED (HIL interlocks & non-operational scope pending)";

  const scopeVerified = scopeRaw.startsWith("VERIFIED");
  const benchParked = scopeRaw.startsWith("PARKED SAFE");
  const scopeState: BadgeState = scopeVerified || benchParked ? "ok" : "warn";

  const termData = readoutData(run.log, "measure_can_bus_termination_ohms");
  const traceData = readoutData(run.log, "capture_rtos_jitter_and_isr_trace");
  const canData = readoutData(run.log, "sweep_can_bus_error_frames");
  const wdData = readoutData(run.log, "probe_watchdog_kick_margin");
  const dmaData = readoutData(run.log, "audit_dma_ring_buffer_watermark");

  // CAN bus termination
  const termDone = termData !== undefined;
  const busOhms = finiteNumber(termData?.bus_resistance_ohm);
  const termAlert = termData?.termination_alert === true;
  const termPass =
    typeof termData?.termination_pass === "boolean"
      ? termData.termination_pass
      : termDone && !termAlert;

  // RTOS trace
  const traceDone = traceData !== undefined;
  const r1Us = finiteNumber(traceData?.response_time_r1_us);
  const jitterUs = finiteNumber(traceData?.jitter_us);
  const isrUs = finiteNumber(traceData?.isr_duration_us);
  const piAlert = traceData?.priority_inversion_alert === true;
  const isrAlert = traceData?.isr_alert === true;
  const overTick = traceData?.over_tick === true;
  const underTick = traceData?.under_tick === true;
  const tickValid =
    typeof traceData?.tick_valid === "boolean"
      ? traceData.tick_valid
      : traceDone && !overTick && !underTick;
  const effectivePiAlert = tickValid && piAlert;
  const effectiveIsrAlert = tickValid && isrAlert;
  const tracePass =
    typeof traceData?.trace_pass === "boolean"
      ? traceData.trace_pass
      : traceDone && tickValid && !piAlert && !isrAlert;

  const traceBins: RtosTraceBin[] | null = Array.isArray(traceData?.trace_bins)
    ? traceData.trace_bins
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const slotMs = finiteNumber(rec.slot_ms);
          const responseUs = finiteNumber(rec.response_us);
          const isrVal = finiteNumber(rec.isr_us);
          if (slotMs === null || responseUs === null || isrVal === null) {
            return null;
          }
          return { slot_ms: slotMs, response_us: responseUs, isr_us: isrVal };
        })
        .filter((pt): pt is RtosTraceBin => pt !== null && pt.slot_ms >= 0)
    : null;

  // CAN error sweep
  const canDone = canData !== undefined;
  const canErrPct = finiteNumber(canData?.can_error_frame_rate_pct);
  const canErrAlert = canData?.can_error_alert === true;
  const overBr = canData?.over_bitrate === true;
  const underBr = canData?.under_bitrate === true;
  const brValid =
    typeof canData?.bitrate_valid === "boolean"
      ? canData.bitrate_valid
      : canDone && !overBr && !underBr;
  const effectiveCanAlert = brValid && canErrAlert;
  const canPass =
    typeof canData?.can_pass === "boolean"
      ? canData.can_pass
      : canDone && brValid && !canErrAlert;

  // Watchdog margin
  const wdDone = wdData !== undefined;
  const wdMarginPct = finiteNumber(wdData?.watchdog_margin_pct);
  const missedKicks = finiteNumber(wdData?.missed_kicks);
  const wdAlert = wdData?.watchdog_alert === true;
  const overWd = wdData?.over_watchdog === true;
  const underWd = wdData?.under_watchdog === true;
  const wdValid =
    typeof wdData?.watchdog_valid === "boolean"
      ? wdData.watchdog_valid
      : wdDone && !overWd && !underWd;
  const effectiveWdAlert = wdValid && wdAlert;
  const wdPass =
    typeof wdData?.watchdog_pass === "boolean"
      ? wdData.watchdog_pass
      : wdDone && wdValid && !wdAlert;

  // DMA ring buffer
  const dmaDone = dmaData !== undefined;
  const ringWmPct = finiteNumber(dmaData?.ring_watermark_pct);
  const droppedFrames = finiteNumber(dmaData?.dropped_frames);
  const dmaAlert = dmaData?.dma_alert === true;
  const overBurst = dmaData?.over_burst === true;
  const underBurst = dmaData?.under_burst === true;
  const burstValid =
    typeof dmaData?.burst_valid === "boolean"
      ? dmaData.burst_valid
      : dmaDone && !overBurst && !underBurst;
  const effectiveDmaAlert = burstValid && dmaAlert;
  const dmaPass =
    typeof dmaData?.dma_pass === "boolean"
      ? dmaData.dma_pass
      : dmaDone && burstValid && !dmaAlert;

  // Card states
  const traceCardState: BadgeState =
    traceDone && !tickValid
      ? "warn"
      : effectivePiAlert || effectiveIsrAlert
        ? "alert"
        : tracePass
          ? "ok"
          : "neutral";

  const canCardState: BadgeState =
    canDone && !brValid
      ? "warn"
      : termAlert || effectiveCanAlert
        ? "alert"
        : termPass && canPass
          ? "ok"
          : "neutral";

  const wdDmaCardState: BadgeState =
    (wdDone && !wdValid) || (dmaDone && !burstValid)
      ? "warn"
      : effectiveWdAlert || effectiveDmaAlert
        ? "alert"
        : wdPass && dmaPass
          ? "ok"
          : "neutral";

  // Left dual timeline plots
  const plotX = 46;
  const plotW = 280;

  // Top subplot: R1 response time (0..1600 us, cap 450 us)
  const r1Y = 32;
  const r1H = 68;
  const tx = (slot: number) =>
    plotX + (Math.min(23, Math.max(0, slot)) / 23) * plotW;
  const r1y = (val: number) =>
    r1Y + r1H - (Math.min(1600, Math.max(0, val)) / 1600) * r1H;
  const r1CapY = r1y(450.0);
  const r1Polyline =
    traceBins && traceBins.length > 1
      ? traceBins
          .map(
            (pt) =>
              `${tx(pt.slot_ms).toFixed(1)},${r1y(pt.response_us).toFixed(1)}`,
          )
          .join(" ")
      : "";

  // Bottom subplot: ISR duration (0..1200 us, cap 100 us)
  const isrY = 124;
  const isrH = 68;
  const isry = (val: number) =>
    isrY + isrH - (Math.min(1200, Math.max(0, val)) / 1200) * isrH;
  const isrCapY = isry(100.0);
  const isrPolyline =
    traceBins && traceBins.length > 1
      ? traceBins
          .map(
            (pt) =>
              `${tx(pt.slot_ms).toFixed(1)},${isry(pt.isr_us).toFixed(1)}`,
          )
          .join(" ")
      : "";

  // Right threshold bars
  const barX = 358;
  const barW = 258;
  const ohmMax = 140.0;
  const ohmCapX = barX + (66.0 / ohmMax) * barW;
  const ohmFillW =
    busOhms !== null
      ? (Math.min(ohmMax, Math.max(0, busOhms)) / ohmMax) * barW
      : 0;

  const canErrMax = 18.0;
  const canErrCapX = barX + (0.5 / canErrMax) * barW;
  const canErrFillW =
    canErrPct !== null
      ? (Math.min(canErrMax, Math.max(0, canErrPct)) / canErrMax) * barW
      : 0;

  const wmCapX = barX + 0.75 * barW;
  const wmFillW =
    ringWmPct !== null
      ? (Math.min(100, Math.max(0, ringWmPct)) / 100) * barW
      : 0;

  // Badges
  let canLabel = "CAN Bus & R_bus: pending";
  let canBadgeState: BadgeState = "neutral";
  if (canDone && !brValid) {
    canLabel = overBr
      ? "CAN Bitrate: OVER-BITRATE (>500 kbps)"
      : "CAN Bitrate: UNDER-BITRATE (<250 kbps)";
    canBadgeState = "warn";
  } else if (termAlert || effectiveCanAlert) {
    canLabel = `CAN: MISSING 120 Ω TERM (${busOhms !== null ? `${busOhms.toFixed(0)} Ω` : ">66 Ω"}${canErrPct !== null ? ` · ${canErrPct.toFixed(1)}% err` : ""})`;
    canBadgeState = "alert";
  } else if (termDone && canDone && termPass && canPass) {
    canLabel = `CAN Bus & R_bus: PASS${busOhms !== null ? ` (${busOhms.toFixed(1)} Ω)` : ""}`;
    canBadgeState = "ok";
  } else if (termDone && termPass) {
    canLabel = "CAN R_bus: PASS · Sweep: pending";
    canBadgeState = "neutral";
  }

  let rtosLabel = "RTOS & Watchdog: pending";
  let rtosBadgeState: BadgeState = "neutral";
  if (traceDone && !tickValid) {
    rtosLabel = overTick
      ? "RTOS Tick: OVER-TICK (>1200 µs)"
      : "RTOS Tick: UNDER-TICK (<800 µs)";
    rtosBadgeState = "warn";
  } else if (wdDone && !wdValid) {
    rtosLabel = overWd
      ? "Watchdog Window: OVER-WINDOW (>30 ms)"
      : "Watchdog Window: UNDER-WINDOW (<15 ms)";
    rtosBadgeState = "warn";
  } else if (effectivePiAlert) {
    rtosLabel = `RTOS: PRIORITY INVERSION (${r1Us !== null ? `R₁ ${r1Us.toFixed(0)} µs` : ">450 µs"}${jitterUs !== null ? ` · jit ${jitterUs.toFixed(0)}` : ""})`;
    rtosBadgeState = "alert";
  } else if (effectiveIsrAlert || effectiveWdAlert) {
    rtosLabel = `RTOS: ISR WATCHDOG STARVATION (${isrUs !== null ? `ISR ${isrUs.toFixed(0)} µs` : ">100 µs"}${wdMarginPct !== null ? ` · WD ${wdMarginPct.toFixed(0)}%` : ""})`;
    rtosBadgeState = "alert";
  } else if (traceDone && wdDone && tracePass && wdPass) {
    rtosLabel = `RTOS & Watchdog: PASS${r1Us !== null ? ` (${r1Us.toFixed(0)} µs)` : ""}`;
    rtosBadgeState = "ok";
  } else if (traceDone && tracePass) {
    rtosLabel = "RTOS Trace: PASS · Watchdog: pending";
    rtosBadgeState = "neutral";
  }

  let dmaLabel = "DMA Ring: pending";
  let dmaBadgeState: BadgeState = "neutral";
  if (dmaDone && !burstValid) {
    dmaLabel = overBurst
      ? "DMA Burst: OVER-BURST (>48 frames)"
      : "DMA Burst: UNDER-BURST (<24 frames)";
    dmaBadgeState = "warn";
  } else if (effectiveDmaAlert) {
    dmaLabel = `DMA: RING OVERRUN (${ringWmPct !== null ? `${ringWmPct.toFixed(0)}%` : ">75%"}${droppedFrames !== null ? ` · ${droppedFrames} drops` : ""})`;
    dmaBadgeState = "alert";
  } else if (dmaPass) {
    dmaLabel = `DMA Ring: PASS${ringWmPct !== null ? ` (${ringWmPct.toFixed(0)}%)` : ""}`;
    dmaBadgeState = "ok";
  }

  const badges: StatusBadge[] = [
    {
      label: benchParked
        ? "HIL Bench: PARKED SAFE"
        : scopeVerified
          ? "HIL Safety: VERIFIED"
          : "HIL Safety: Unverified",
      state: scopeState,
    },
    { label: canLabel, state: canBadgeState },
    { label: rtosLabel, state: rtosBadgeState },
    { label: dmaLabel, state: dmaBadgeState },
  ];

  const svg = (
    <>
      <desc>
        {`RTOS scheduling jitter, CAN bus termination, and hardware watchdog schematic showing R1 task response trace, ISR duration trace, CAN differential bus resistance, CAN error-frame rate, and DMA ring-buffer watermark gauges derived strictly from visible telemetry. ${badges.map((b) => b.label).join(". ")}.`}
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

      {/* Left card: R1 Response & ISR Duration Timeline Traces */}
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
        RTOS R₁ Response &amp; ISR Trace
      </text>
      <text
        x="328"
        y="24"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(traceCardState)}
      >
        {traceDone && !tickValid
          ? overTick
            ? "OVER-TICK"
            : "UNDER-TICK"
          : effectivePiAlert
            ? "PRIORITY INVERSION!"
            : effectiveIsrAlert
              ? "ISR BLOCKING!"
              : r1Us !== null
                ? `R₁ ${r1Us.toFixed(0)} µs`
                : "hil standby"}
      </text>

      {/* Top subplot: R1 response time */}
      <rect
        x={plotX}
        y={r1Y}
        width={plotW}
        height={r1H}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      <line
        x1={plotX}
        y1={r1CapY.toFixed(1)}
        x2={plotX + plotW}
        y2={r1CapY.toFixed(1)}
        stroke="var(--paper)"
        strokeWidth="3.2"
      />
      <line
        x1={plotX}
        y1={r1CapY.toFixed(1)}
        x2={plotX + plotW}
        y2={r1CapY.toFixed(1)}
        stroke="var(--warn-ink)"
        strokeWidth="1.4"
        strokeDasharray="3 2"
      />
      <text
        x="42"
        y={r1Y + 7}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        1600
      </text>
      <text
        x="42"
        y={r1CapY + 3}
        textAnchor="end"
        fontSize="7.5"
        fontWeight="700"
        fill="var(--warn-ink)"
      >
        450
      </text>
      <text
        x="42"
        y={r1Y + r1H}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        0 µs
      </text>
      {traceBins && traceBins.length > 1 ? (
        <polyline
          points={r1Polyline}
          fill="none"
          stroke={effectivePiAlert ? "var(--legend-secondary)" : "var(--pine)"}
          strokeWidth="2"
        />
      ) : (
        <text
          x={plotX + plotW / 2}
          y={r1Y + r1H / 2 + 3}
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Capture RTOS trace to plot R₁(t)
        </text>
      )}
      <text
        x={plotX + plotW}
        y={r1Y + r1H + 10}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        Task τ₁ response R₁ (cap 450 µs)
      </text>

      {/* Bottom subplot: ISR duration */}
      <text
        x={plotX}
        y={isrY - 4}
        fontSize="8"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        ISR Duration Trace (cap 100 µs)
      </text>
      <rect
        x={plotX}
        y={isrY}
        width={plotW}
        height={isrH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      <line
        x1={plotX}
        y1={isrCapY.toFixed(1)}
        x2={plotX + plotW}
        y2={isrCapY.toFixed(1)}
        stroke="var(--paper)"
        strokeWidth="3.2"
      />
      <line
        x1={plotX}
        y1={isrCapY.toFixed(1)}
        x2={plotX + plotW}
        y2={isrCapY.toFixed(1)}
        stroke="var(--warn-ink)"
        strokeWidth="1.4"
        strokeDasharray="3 2"
      />
      <text
        x="42"
        y={isrY + 7}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        1200
      </text>
      <text
        x="42"
        y={isrY + isrH}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        0 µs
      </text>
      {traceBins && traceBins.length > 1 ? (
        <polyline
          points={isrPolyline}
          fill="none"
          stroke={
            effectiveIsrAlert
              ? "var(--legend-secondary)"
              : "var(--legend-tertiary)"
          }
          strokeWidth="2"
        />
      ) : (
        <text
          x={plotX + plotW / 2}
          y={isrY + isrH / 2 + 3}
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Capture RTOS trace to plot ISR duration
        </text>
      )}
      <text
        x={plotX + plotW}
        y={isrY + isrH + 11}
        textAnchor="end"
        fontSize="7.5"
        fill="var(--muted)"
      >
        {jitterUs !== null
          ? `Jitter ${jitterUs.toFixed(1)} µs · ISR ${isrUs !== null ? isrUs.toFixed(1) : "—"} µs`
          : "Capture window (0 – 23 ms)"}
      </text>

      {/* Top-right card: CAN Termination & Error Sweep */}
      <rect
        x="348"
        y="10"
        width="278"
        height="98"
        rx="6"
        fill={themeFill(canCardState)}
        stroke={adaptiveThemeStroke(canCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="24"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        CAN Termination &amp; Errors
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
          ? "DRIVERS OFF"
          : scopeVerified
            ? "HIL ARMED"
            : "VERIFY HIL"}
      </text>

      <ThresholdBar
        x={barX}
        y={41}
        width={barW}
        height={11}
        label="CAN R_bus (target 54–66 Ω)"
        readout={
          busOhms !== null
            ? `${busOhms.toFixed(1)} Ω${termAlert ? " OPEN TERM!" : ""}`
            : "pending"
        }
        readoutFill={termAlert ? "var(--alert-ink)" : "var(--graph-text)"}
        fillWidth={busOhms !== null ? ohmFillW : null}
        fillColor={termAlert ? "var(--legend-secondary)" : "var(--pine)"}
        thresholdX={ohmCapX}
      />

      <ThresholdBar
        x={barX}
        y={75}
        width={barW}
        height={11}
        label="CAN Error Rate (cap 0.5%)"
        readout={
          canErrPct !== null
            ? `${canErrPct.toFixed(2)}%${canDone && !brValid ? (overBr ? " OVER-BR" : " UNDER-BR") : effectiveCanAlert ? " RINGING!" : ""}`
            : "pending"
        }
        readoutFill={
          canDone && !brValid
            ? "var(--warn-ink)"
            : effectiveCanAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={canErrPct !== null ? canErrFillW : null}
        fillColor={
          effectiveCanAlert
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
        thresholdX={canErrCapX}
      />

      {/* Bottom-right card: Watchdog Margin & DMA Ring Watermark */}
      <rect
        x="348"
        y="114"
        width="278"
        height="96"
        rx="6"
        fill={themeFill(wdDmaCardState)}
        stroke={adaptiveThemeStroke(wdDmaCardState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="128"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Watchdog &amp; DMA Ring Buffer
      </text>
      <text
        x="616"
        y="128"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(wdDmaCardState)}
      >
        {wdDone && !wdValid
          ? overWd
            ? "OVER-WINDOW"
            : "UNDER-WINDOW"
          : dmaDone && !burstValid
            ? overBurst
              ? "OVER-BURST"
              : "UNDER-BURST"
            : effectiveWdAlert
              ? "WD STARVED!"
              : effectiveDmaAlert
                ? "DMA OVERRUN!"
                : wdPass && dmaPass
                  ? "HIL NOMINAL"
                  : "pending"}
      </text>

      <ThresholdBar
        x={barX}
        y={145}
        width={barW}
        height={11}
        label="DMA Watermark (cap 75%)"
        readout={
          ringWmPct !== null
            ? `${ringWmPct.toFixed(1)}%${dmaDone && !burstValid ? (overBurst ? " OVER-BURST" : " UNDER-BURST") : effectiveDmaAlert ? " OVERRUN!" : ""}`
            : "—"
        }
        readoutFill={
          dmaDone && !burstValid
            ? "var(--warn-ink)"
            : effectiveDmaAlert
              ? "var(--alert-ink)"
              : "var(--graph-text)"
        }
        fillWidth={ringWmPct !== null ? wmFillW : null}
        fillColor={
          effectiveDmaAlert ? "var(--legend-secondary)" : "var(--pine)"
        }
        thresholdX={wmCapX}
      />

      <text
        x="358"
        y="186"
        fontSize="9.2"
        fontWeight="700"
        fill={themeInk(wdDmaCardState)}
      >
        {`${wdMarginPct !== null ? `WD ${wdMarginPct.toFixed(0)}%` : "WD pending"} · ${missedKicks !== null ? `${missedKicks} miss` : "miss pending"} · ${droppedFrames !== null ? `${droppedFrames} drops` : "drops pending"}`}
      </text>
      <text x="358" y="201" fontSize="7.8" fill="var(--muted)">
        {benchParked
          ? "CAN drivers disabled · HIL stimulus halted · safe"
          : "Targets: 60 Ω · R₁ ≤ 450 µs · WD ≥ 25% · DMA ≤ 75%"}
      </text>
    </>
  );

  return {
    heading: "Synthetic RTOS jitter, CAN bus termination & watchdog schematic",
    caption:
      "Displays live RTOS R₁ task-response and ISR duration timelines, CANH–CANL bus resistance, CAN error-frame rate, watchdog kick margin, and DMA ring-buffer watermark gauges derived strictly from visible telemetry.",
    badges,
    svg,
  };
}
