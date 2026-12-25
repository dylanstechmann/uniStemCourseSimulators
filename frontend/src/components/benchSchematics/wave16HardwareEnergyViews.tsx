import type { BenchRun } from "../../types";
import {
  finiteNumber,
  panelMap,
  readoutData,
  themeFill,
  themeInk,
  themeStroke,
  type BadgeState,
  type SchematicView,
  type StatusBadge,
} from "./shared";

function wave16Stroke(state: BadgeState): string {
  return state === "alert" ? "var(--legend-secondary)" : themeStroke(state);
}

type NyquistPoint = {
  freq_hz: number;
  z_real_mohm: number;
  z_neg_imag_mohm: number;
};

/* 1. Lithium-Cell Cycling, EIS Impedance & Thermal-Interlock Triage -------- */

export function buildBatteryEisCapacityView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic lithium-cell cycler & EIS bench");
  const interlockRaw =
    bench.get("Enclosure thermal interlock") ??
    "NOT VERIFIED (enclosure thermal interlock & scope boundary pending)";

  const interlockVerified = interlockRaw.startsWith("VERIFIED");
  const loadParked = interlockRaw.startsWith("PARKED SAFE");
  const boundaryState: BadgeState =
    interlockVerified || loadParked ? "ok" : "warn";

  const ocvData = readoutData(run.log, "scan_four_cell_ocv_balance");
  const tcData = readoutData(run.log, "check_thermocouple_continuity");
  const eisData = readoutData(run.log, "run_eis_sweep");
  const pulseData = readoutData(run.log, "run_1c_discharge_pulse");
  const ceData = readoutData(run.log, "audit_coulombic_efficiency_retention");

  // 4-cell OCV balance (strictly from structured readout.data)
  const ocvDone = ocvData !== undefined;
  const rawCells = ocvData?.cell_voltages_v;
  const cellVoltages: number[] | null =
    Array.isArray(rawCells) &&
    rawCells.length === 4 &&
    rawCells.every((v) => typeof v === "number" && Number.isFinite(v))
      ? (rawCells as number[])
      : null;
  const spreadMv = finiteNumber(ocvData?.spread_mv);
  const balancePass = ocvData?.balance_pass === true;
  const balanceAlert = ocvDone && !balancePass;
  const balanceState: BadgeState = !ocvDone
    ? "neutral"
    : balanceAlert
      ? "alert"
      : "ok";

  // Thermocouple continuity
  const tcDone = tcData !== undefined;
  const tcPass = tcData?.tc_pass === true;
  const tcOpenChannel =
    typeof tcData?.open_channel === "string" ? tcData.open_channel : null;
  const tcAlert = tcDone && !tcPass;

  // EIS Randles Nyquist parameters & points
  const eisDone = eisData !== undefined;
  const rSMohm = finiteNumber(eisData?.r_s_mohm);
  const rCtMohm = finiteNumber(eisData?.r_ct_mohm);
  const ohmicAlert = eisData?.ohmic_alert === true;
  const ctAlert = eisData?.ct_alert === true;
  const ampAlert = eisData?.amplitude_alert === true;
  const eisState: BadgeState = !eisDone
    ? "neutral"
    : ohmicAlert || ctAlert
      ? "alert"
      : ampAlert
        ? "warn"
        : "ok";

  const nyquistPoints: NyquistPoint[] | null = Array.isArray(
    eisData?.nyquist_points,
  )
    ? eisData.nyquist_points
        .map((pt: unknown) => {
          const rec = (pt ?? {}) as Record<string, unknown>;
          const freqHz = finiteNumber(rec.freq_hz);
          const zReal = finiteNumber(rec.z_real_mohm);
          const zNegImag = finiteNumber(rec.z_neg_imag_mohm);
          if (freqHz === null || zReal === null || zNegImag === null) {
            return null;
          }
          return {
            freq_hz: freqHz,
            z_real_mohm: zReal,
            z_neg_imag_mohm: zNegImag,
          };
        })
        .filter((pt): pt is NyquistPoint => pt !== null && pt.z_real_mohm > 0)
    : null;

  // 1C discharge pulse & capacity-retention / CE
  const pulseDone = pulseData !== undefined;
  const interlockTripped = pulseData?.interlock_tripped === true;
  const earlyCutoff = pulseData?.early_cutoff === true;
  const sagAlert = pulseData?.sag_alert === true;

  const ceDone = ceData !== undefined;
  const retentionPct = finiteNumber(ceData?.capacity_retention_pct);
  const cePct = finiteNumber(ceData?.coulombic_eff_pct);
  const retentionPass = ceData?.retention_pass === true;
  const cePass = ceData?.ce_pass === true;

  const thermalState: BadgeState =
    tcAlert || interlockTripped
      ? "alert"
      : tcDone
        ? "ok"
        : interlockVerified || loadParked
          ? "ok"
          : "neutral";

  const retentionState: BadgeState = interlockTripped
    ? "warn"
    : ceDone
      ? retentionPass && cePass && !sagAlert
        ? "ok"
        : "alert"
      : pulseDone && (earlyCutoff || sagAlert)
        ? "alert"
        : "neutral";

  // Nyquist plot scaling (left card: x=46..326, y=34..176)
  const plotX = 46;
  const plotY = 34;
  const plotW = 280;
  const plotH = 142;

  const maxPtReal =
    nyquistPoints && nyquistPoints.length > 0
      ? Math.max(...nyquistPoints.map((p) => p.z_real_mohm))
      : 0;
  const maxPtImag =
    nyquistPoints && nyquistPoints.length > 0
      ? Math.max(...nyquistPoints.map((p) => p.z_neg_imag_mohm))
      : 0;
  const rTotal =
    rSMohm !== null && rCtMohm !== null ? rSMohm + rCtMohm : maxPtReal;
  const zRealMax = Math.max(
    120,
    Math.ceil(Math.max(rTotal + 18, maxPtReal + 12) / 50) * 50,
  );
  const zImagMax = Math.max(
    60,
    Math.ceil(Math.max((rCtMohm ?? 0) * 0.65 + 15, maxPtImag + 10) / 25) * 25,
  );

  const sx = (val: number) =>
    plotX + (Math.min(zRealMax, Math.max(0, val)) / zRealMax) * plotW;
  const sy = (val: number) =>
    plotY + plotH - (Math.min(zImagMax, Math.max(0, val)) / zImagMax) * plotH;

  const polylinePts = nyquistPoints
    ? nyquistPoints
        .map(
          (pt) =>
            `${sx(pt.z_real_mohm).toFixed(1)},${sy(pt.z_neg_imag_mohm).toFixed(1)}`,
        )
        .join(" ")
    : "";

  const cellMaxV = cellVoltages ? Math.max(...cellVoltages) : 3.85;

  const cellsTcBadgeLabel = tcAlert
    ? `TC: OPEN CIRCUIT (${tcOpenChannel ?? "Fault"})`
    : balanceAlert
      ? `4S OCV: IMBALANCED (${spreadMv !== null ? `${spreadMv.toFixed(1)} mV` : "high"})`
      : ocvDone && tcDone && balancePass && tcPass
        ? `Cells & TCs: PASS${spreadMv !== null ? ` (${spreadMv.toFixed(1)} mV)` : ""}`
        : ocvDone && balancePass
          ? "OCV: PASS · TC: pending"
          : tcDone && tcPass
            ? "TC: PASS · OCV: pending"
            : "Cells & TCs: pending";

  const cellsTcBadgeState: BadgeState =
    tcAlert || balanceAlert
      ? "alert"
      : ocvDone && tcDone && balancePass && tcPass
        ? "ok"
        : "neutral";

  const eisFlagLabels: string[] = [];
  if (ohmicAlert) eisFlagLabels.push("OHMIC RISE");
  if (ctAlert) eisFlagLabels.push("POLARIZATION");
  if (ampAlert) eisFlagLabels.push("NONLINEAR >15 mV");

  const eisBadgeLabel = !eisDone
    ? "EIS Nyquist: pending"
    : eisFlagLabels.length > 0
      ? ohmicAlert
        ? `EIS: R_s ${rSMohm !== null ? `${rSMohm.toFixed(1)} mΩ` : "HIGH"} (${eisFlagLabels.join(" · ")})`
        : ctAlert
          ? `EIS: R_ct ${rCtMohm !== null ? `${rCtMohm.toFixed(1)} mΩ` : "HIGH"} (${eisFlagLabels.join(" · ")})`
          : `EIS: ${eisFlagLabels.join(" · ")}`
      : rSMohm !== null && rCtMohm !== null
        ? `EIS: R_s ${rSMohm.toFixed(1)} · R_ct ${rCtMohm.toFixed(1)} mΩ (PASS)`
        : "EIS Nyquist: pending";

  const pulseRetentionBadgeLabel = interlockTripped
    ? "1C Pulse: INTERLOCK TRIP (0 A)"
    : ceDone && retentionPct !== null
      ? `Retention: ${retentionPct.toFixed(1)}%${cePct !== null ? ` · CE ${cePct.toFixed(2)}%` : ""}${sagAlert ? " · HIGH SAG" : ""}${earlyCutoff ? " · EARLY CUTOFF" : ""} (${retentionPass && cePass && !sagAlert && !earlyCutoff ? "PASS" : "ALERT"})`
      : pulseDone && earlyCutoff
        ? "1C Pulse: EARLY 3.0 V CUTOFF"
        : pulseDone && sagAlert
          ? "1C Pulse: HIGH SAG"
          : "Pulse & Retention: pending";

  const badges: StatusBadge[] = [
    {
      label: loadParked
        ? "Load: PARKED SAFE (0 A)"
        : interlockVerified
          ? "Interlock: VERIFIED (Bus Armed)"
          : "Interlock: Unverified",
      state: boundaryState,
    },
    {
      label: cellsTcBadgeLabel,
      state: cellsTcBadgeState,
    },
    {
      label: eisBadgeLabel,
      state: eisState,
    },
    {
      label: pulseRetentionBadgeLabel,
      state: retentionState,
    },
  ];

  const svg = (
    <>
      <desc>
        {`Lithium-cell Randles Nyquist EIS semicircle, 4-cell OCV balance bar chart, and thermal-interlock / capacity-retention schematic. ${badges.map((b) => b.label).join(". ")}.`}
      </desc>
      {/* Theme-adaptive backdrop overriding light frame default */}
      <rect
        x="1"
        y="1"
        width="638"
        height="218"
        rx="8"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />

      {/* Left card: Live Randles Nyquist EIS Semicircle (-Z'' vs Z') */}
      <rect
        x="14"
        y="10"
        width="324"
        height="200"
        rx="6"
        fill="var(--paper)"
        stroke={wave16Stroke(eisState)}
        strokeWidth="1.4"
      />
      <text
        x="24"
        y="24"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Randles EIS Nyquist (−Z″ vs. Z′)
      </text>
      <text
        x="328"
        y="24"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="600"
        fill={themeInk(eisState)}
      >
        {ampAlert
          ? "NONLINEAR >15 mV"
          : rSMohm !== null && rCtMohm !== null
            ? `R_s ${rSMohm.toFixed(1)} · R_ct ${rCtMohm.toFixed(1)} mΩ`
            : "0.1 Hz–10 kHz standby"}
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
      {[0.25, 0.5, 0.75].map((f) => (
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

      {/* Y-axis ticks */}
      <text
        x="42"
        y={plotY + 6}
        textAnchor="end"
        fontSize="8"
        fill="var(--muted)"
      >
        {zImagMax}
      </text>
      <text
        x="42"
        y={plotY + plotH / 2 + 3}
        textAnchor="end"
        fontSize="8"
        fill="var(--muted)"
      >
        {Math.round(zImagMax / 2)}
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
        −Z″ (mΩ)
      </text>

      {/* X-axis ticks & label */}
      <text
        x={plotX}
        y="188"
        textAnchor="start"
        fontSize="8"
        fill="var(--muted)"
      >
        0
      </text>
      <text
        x={plotX + plotW / 2}
        y="188"
        textAnchor="middle"
        fontSize="8"
        fill="var(--muted)"
      >
        {Math.round(zRealMax / 2)}
      </text>
      <text
        x={plotX + plotW}
        y="188"
        textAnchor="end"
        fontSize="8"
        fill="var(--muted)"
      >
        {zRealMax} mΩ
      </text>
      <text
        x={plotX + plotW / 2}
        y="202"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="600"
        fill="var(--muted)"
      >
        Z′ Real Impedance (mΩ)
      </text>

      {nyquistPoints && nyquistPoints.length > 0 ? (
        <>
          {/* R_s and R_s + R_ct vertical markers */}
          {rSMohm !== null && (
            <>
              <line
                x1={sx(rSMohm).toFixed(1)}
                y1={plotY + 12}
                x2={sx(rSMohm).toFixed(1)}
                y2={plotY + plotH}
                stroke={ohmicAlert ? "var(--legend-secondary)" : "var(--pine)"}
                strokeWidth="1.2"
                strokeDasharray="3 2"
              />
              <circle
                cx={sx(rSMohm).toFixed(1)}
                cy={plotY + plotH}
                r="3.4"
                fill={ohmicAlert ? "var(--legend-secondary)" : "var(--pine)"}
              />
              <text
                x={Math.min(plotX + plotW - 34, sx(rSMohm) + 4).toFixed(1)}
                y={plotY + 20}
                fontSize="8"
                fontWeight="700"
                fill={ohmicAlert ? "var(--alert-ink)" : "var(--ok-ink)"}
              >
                R_s
              </text>
            </>
          )}
          {rSMohm !== null && rCtMohm !== null && (
            <>
              <line
                x1={sx(rSMohm + rCtMohm).toFixed(1)}
                y1={plotY + 24}
                x2={sx(rSMohm + rCtMohm).toFixed(1)}
                y2={plotY + plotH}
                stroke={
                  ctAlert ? "var(--legend-secondary)" : "var(--legend-tertiary)"
                }
                strokeWidth="1.2"
                strokeDasharray="3 2"
              />
              <circle
                cx={sx(rSMohm + rCtMohm).toFixed(1)}
                cy={plotY + plotH}
                r="3.4"
                fill={
                  ctAlert ? "var(--legend-secondary)" : "var(--legend-tertiary)"
                }
              />
              <text
                x={Math.min(
                  plotX + plotW - 44,
                  sx(rSMohm + rCtMohm) + 3,
                ).toFixed(1)}
                y={plotY + 33}
                fontSize="8"
                fontWeight="700"
                fill={ctAlert ? "var(--alert-ink)" : "var(--legend-tertiary)"}
              >
                R_s+R_ct
              </text>
            </>
          )}

          {/* Nyquist semicircle trace */}
          <polyline
            points={polylinePts}
            fill="none"
            stroke={
              ohmicAlert || ctAlert ? "var(--legend-secondary)" : "var(--pine)"
            }
            strokeWidth="2.1"
          />
          {nyquistPoints.map((pt, idx) => (
            <circle
              key={idx}
              cx={sx(pt.z_real_mohm).toFixed(1)}
              cy={sy(pt.z_neg_imag_mohm).toFixed(1)}
              r="2.6"
              fill={
                ohmicAlert || ctAlert
                  ? "var(--legend-secondary)"
                  : "var(--pine)"
              }
              stroke="var(--paper)"
              strokeWidth="0.8"
            />
          ))}
        </>
      ) : (
        <>
          <path
            d={`M ${plotX + 32} ${plotY + plotH - 4} A 48 44 0 0 1 ${plotX + 128} ${plotY + plotH - 4}`}
            fill="none"
            stroke="var(--graph-border)"
            strokeWidth="1.3"
            strokeDasharray="4 4"
          />
          <text
            x={plotX + plotW / 2}
            y={plotY + plotH / 2}
            textAnchor="middle"
            fontSize="9"
            fill="var(--muted)"
          >
            Run 0.1 Hz–10 kHz EIS sweep to plot Nyquist arc
          </text>
        </>
      )}

      {/* Top-right card: 4-Cell Voltage Balance Bar Chart */}
      <rect
        x="348"
        y="10"
        width="278"
        height="108"
        rx="6"
        fill={themeFill(balanceState)}
        stroke={wave16Stroke(balanceState)}
        strokeWidth="1.4"
      />
      <text
        x="358"
        y="24"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        4S Cell OCV Balance (3.0–4.2 V)
      </text>
      <text
        x="616"
        y="24"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(balanceState)}
      >
        {spreadMv !== null
          ? `ΔV ${spreadMv.toFixed(1)} mV${balanceAlert ? " IMBAL!" : " OK"}`
          : "pending scan"}
      </text>

      {/* Bar chart inner frame */}
      <rect
        x="358"
        y="31"
        width="258"
        height="66"
        rx="4"
        fill="var(--paper)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      {/* 3.0 V cutoff baseline */}
      <line
        x1="364"
        y1="91"
        x2="610"
        y2="91"
        stroke="var(--warn-border)"
        strokeWidth="1"
        strokeDasharray="3 2"
      />
      {[0, 1, 2, 3].map((idx) => {
        const bx = 374 + idx * 60;
        const barW = 38;
        const v = cellVoltages ? cellVoltages[idx] : null;
        const isLowCell = v !== null && cellMaxV - v > 0.025;
        const frac =
          v !== null ? Math.min(1, Math.max(0.05, (v - 3.0) / 1.2)) : 0;
        const hPx = v !== null ? Math.max(6, frac * 46) : 10;
        const by = 91 - hPx;
        const fill =
          v === null
            ? "var(--wash)"
            : isLowCell
              ? "var(--legend-secondary)"
              : "var(--pine)";
        return (
          <g key={idx}>
            <rect
              x={bx}
              y={by.toFixed(1)}
              width={barW}
              height={hPx.toFixed(1)}
              rx="2"
              fill={fill}
              stroke={v === null ? "var(--graph-border)" : "none"}
              strokeWidth="1"
            />
            <text
              x={bx + barW / 2}
              y={Math.max(41, by - 3).toFixed(1)}
              textAnchor="middle"
              fontSize="8"
              fontWeight="700"
              fill={
                v === null
                  ? "var(--muted)"
                  : isLowCell
                    ? "var(--alert-ink)"
                    : "var(--graph-text)"
              }
            >
              {v !== null ? `${v.toFixed(2)}V` : "—"}
            </text>
            <text
              x={bx + barW / 2}
              y="110"
              textAnchor="middle"
              fontSize="8.5"
              fontWeight="700"
              fill={isLowCell ? "var(--alert-ink)" : "var(--graph-text)"}
            >
              {`C${idx + 1}`}
            </text>
          </g>
        );
      })}

      {/* Bottom-right card: Thermal-Interlock & Capacity-Retention Badges */}
      <rect
        x="348"
        y="124"
        width="278"
        height="86"
        rx="6"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1.4"
      />

      {/* Inset 1: Thermal Interlock badge */}
      <rect
        x="358"
        y="134"
        width="124"
        height="66"
        rx="5"
        fill={themeFill(thermalState)}
        stroke={wave16Stroke(thermalState)}
        strokeWidth="1.4"
      />
      <text
        x="420"
        y="149"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Thermal Interlock
      </text>
      <text
        x="420"
        y="169"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill={themeInk(thermalState)}
      >
        {tcAlert
          ? `${tcOpenChannel ?? "TC"} OPEN`
          : tcDone
            ? "4/4 TC PASS"
            : "TC Pending"}
      </text>
      <text
        x="420"
        y="187"
        textAnchor="middle"
        fontSize="8"
        fontWeight="600"
        fill={themeInk(thermalState)}
      >
        {loadParked
          ? "Load Parked (0 A)"
          : interlockTripped
            ? "1C LOAD TRIPPED!"
            : interlockVerified
              ? "Enclosure Armed"
              : "Verify Interlock"}
      </text>

      {/* Inset 2: Capacity Retention & CE badge */}
      <rect
        x="492"
        y="134"
        width="124"
        height="66"
        rx="5"
        fill={themeFill(retentionState)}
        stroke={wave16Stroke(retentionState)}
        strokeWidth="1.4"
      />
      <text
        x="554"
        y="149"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Retention &amp; CE
      </text>
      <text
        x="554"
        y="169"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill={themeInk(retentionState)}
      >
        {retentionPct !== null
          ? `${retentionPct.toFixed(1)}%`
          : interlockTripped
            ? "0.0 A TRIP"
            : sagAlert
              ? "HIGH SAG"
              : "Cap —"}
      </text>
      <text
        x="554"
        y="187"
        textAnchor="middle"
        fontSize="8"
        fontWeight="600"
        fill={themeInk(retentionState)}
      >
        {earlyCutoff
          ? "Early 3.0 V Cutoff"
          : sagAlert
            ? cePct !== null
              ? `CE ${cePct.toFixed(2)}% · HIGH SAG`
              : "HIGH SAG"
            : cePct !== null
              ? `CE ${cePct.toFixed(2)}% (≥99%)`
              : "Target ≥ 92%"}
      </text>
    </>
  );

  return {
    heading:
      "Synthetic lithium-cell Nyquist EIS, 4-cell balance & thermal-interlock schematic",
    caption:
      "Displays the live Randles Nyquist EIS semicircle (−Z″ vs. Z′ with R_s and R_s+R_ct markers), 4-cell open-circuit voltage balance chart, and thermal-interlock / capacity-retention badges derived strictly from visible bench telemetry.",
    badges,
    svg,
  };
}

/* 2. Cleanroom Positive-Pressure Cascade, HEPA Integrity & Particle Triage - */

export function buildCleanroomHepaCascadeView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic ISO-7 cleanroom & HEPA bench");
  const scopeRaw =
    bench.get("Manometer zero & AHU boundary") ??
    "NOT ZEROED (manometer zero-check & non-certification scope pending)";

  const manometerZeroed = scopeRaw.startsWith("ZEROED");
  const ahuStandby = scopeRaw.startsWith("AHU SAFE STANDBY");
  const scopeState: BadgeState = manometerZeroed || ahuStandby ? "ok" : "warn";

  const cascadeData = readoutData(run.log, "scan_zone_pressure_cascade");
  const filterData = readoutData(run.log, "read_filter_static_pressure_drops");
  const hepaData = readoutData(run.log, "scan_hepa_face_and_perimeter_leak");
  const particleData = readoutData(run.log, "sweep_optical_particle_counter");
  const doorData = readoutData(run.log, "inspect_door_seal_and_interlock");

  // 3-zone cascade pressures (strictly from structured readout.data)
  const cascadeDone = cascadeData !== undefined;
  const dpSA = finiteNumber(cascadeData?.dp_suite_to_airlock_pa);
  const dpAC = finiteNumber(cascadeData?.dp_airlock_to_corridor_pa);
  const suiteVsCorrRaw = finiteNumber(cascadeData?.suite_vs_corridor_pa);
  const suiteVsCorr =
    suiteVsCorrRaw !== null
      ? suiteVsCorrRaw
      : dpSA !== null && dpAC !== null
        ? Number((dpSA + dpAC).toFixed(1))
        : null;
  const reversalAlert =
    cascadeData?.reversal_alert === true ||
    (dpSA !== null && dpSA < 0) ||
    (dpAC !== null && dpAC < 0);
  const cascadePass = cascadeData?.cascade_pass === true;
  const cascadeState: BadgeState = !cascadeDone
    ? "neutral"
    : reversalAlert
      ? "alert"
      : cascadePass
        ? "ok"
        : "warn";

  // Filter static pressure drops
  const filterDone = filterData !== undefined;
  const prefilterDp = finiteNumber(filterData?.prefilter_dp_pa);
  const hepaDp = finiteNumber(filterData?.hepa_dp_pa);
  const prefilterAlert = filterData?.prefilter_alert === true;
  const hepaDpAlert = filterData?.hepa_dp_alert === true;
  const filtersPass =
    typeof filterData?.filters_pass === "boolean"
      ? filterData.filters_pass
      : filterDone && !prefilterAlert && !hepaDpAlert;

  // HEPA face velocity & perimeter leak
  const hepaDone = hepaData !== undefined;
  const faceVel = finiteNumber(hepaData?.face_velocity_m_s);
  const leakPct = finiteNumber(hepaData?.perimeter_leak_pct);
  const scanSpeedValid =
    typeof hepaData?.speed_valid === "boolean" ? hepaData.speed_valid : true;
  const leakAlert = hepaData?.leak_alert === true;
  const velAlert = hepaData?.velocity_alert === true;
  const hepaPass =
    typeof hepaData?.hepa_pass === "boolean"
      ? hepaData.hepa_pass
      : hepaDone && scanSpeedValid && !leakAlert && !velAlert;

  // Door seal & interlock
  const doorDone = doorData !== undefined;
  const doorPass = doorData?.door_pass === true;
  const doorFail = doorDone && !doorPass;

  // 0.5 um particles
  const particleDone = particleData !== undefined;
  const particles = finiteNumber(particleData?.particles_05_per_m3);
  const volumeValid =
    typeof particleData?.volume_valid === "boolean"
      ? particleData.volume_valid
      : true;
  const iso7Pass = particleData?.iso7_pass === true;
  const particleState: BadgeState = !particleDone
    ? "neutral"
    : !iso7Pass
      ? "alert"
      : !volumeValid
        ? "warn"
        : "ok";

  const filterCardState: BadgeState =
    prefilterAlert || hepaDpAlert || leakAlert
      ? "alert"
      : velAlert || (hepaDone && !scanSpeedValid)
        ? "warn"
        : filterDone && hepaDone && filtersPass && hepaPass
          ? "ok"
          : "neutral";

  const suiteZoneState: BadgeState =
    reversalAlert || leakAlert
      ? "alert"
      : velAlert ||
          (hepaDone && !scanSpeedValid) ||
          (cascadeDone && !cascadePass)
        ? "warn"
        : cascadeDone || hepaDone
          ? "ok"
          : "neutral";

  const airlockZoneState: BadgeState = doorFail
    ? "alert"
    : cascadeDone && !cascadePass
      ? "warn"
      : doorDone || cascadeDone
        ? "ok"
        : "neutral";

  const filterBarX = 24;
  const filterBarW = 282;
  const filterMaxPa = 450;
  const preFillW =
    prefilterDp !== null
      ? (Math.min(filterMaxPa, Math.max(0, prefilterDp)) / filterMaxPa) *
        filterBarW
      : 0;
  const hepaFillW =
    hepaDp !== null
      ? (Math.min(filterMaxPa, Math.max(0, hepaDp)) / filterMaxPa) * filterBarW
      : 0;
  const preLimitX = filterBarX + (250 / filterMaxPa) * filterBarW;
  const hepaLimitX = filterBarX + (350 / filterMaxPa) * filterBarW;

  const ptBarX = 338;
  const ptBarW = 278;
  const ptMax = 900000;
  const ptFillW =
    particles !== null
      ? (Math.min(ptMax, Math.max(0, particles)) / ptMax) * ptBarW
      : 0;
  const iso7CapX = ptBarX + (352000 / ptMax) * ptBarW;

  const formatSignedPa = (val: number | null) =>
    val === null ? "—" : `${val >= 0 ? "+" : ""}${val.toFixed(1)} Pa`;

  const allFiltersHepaDoorDone = filterDone && hepaDone && doorDone;
  const allFiltersHepaDoorPass =
    allFiltersHepaDoorDone && filtersPass && hepaPass && doorPass;

  let filtersHepaDoorBadgeLabel = "Filters & Door: pending";
  let filtersHepaDoorBadgeState: BadgeState = "neutral";
  if (leakAlert) {
    filtersHepaDoorBadgeLabel = `HEPA: GASKET LEAK (${leakPct !== null ? `${leakPct.toFixed(3)}%` : ">0.01%"})`;
    filtersHepaDoorBadgeState = "alert";
  } else if (prefilterAlert) {
    filtersHepaDoorBadgeLabel = `Prefilter: LOADED (${prefilterDp !== null ? `${prefilterDp.toFixed(0)} Pa` : ">250 Pa"})`;
    filtersHepaDoorBadgeState = "alert";
  } else if (hepaDpAlert) {
    filtersHepaDoorBadgeLabel = `HEPA ΔP: LOADED (${hepaDp !== null ? `${hepaDp.toFixed(0)} Pa` : ">350 Pa"})`;
    filtersHepaDoorBadgeState = "alert";
  } else if (doorFail) {
    filtersHepaDoorBadgeLabel = "Airlock Door: INTERLOCK FAIL";
    filtersHepaDoorBadgeState = "alert";
  } else if (hepaDone && !scanSpeedValid) {
    filtersHepaDoorBadgeLabel = "HEPA: SCAN TOO FAST";
    filtersHepaDoorBadgeState = "warn";
  } else if (hepaDone && velAlert) {
    filtersHepaDoorBadgeLabel = `HEPA: LOW FACE VEL (${faceVel !== null ? `${faceVel.toFixed(2)} m/s` : "low"})`;
    filtersHepaDoorBadgeState = "warn";
  } else if (allFiltersHepaDoorPass) {
    filtersHepaDoorBadgeLabel = "Filters, HEPA & Door: PASS";
    filtersHepaDoorBadgeState = "ok";
  } else if (filterDone || hepaDone || doorDone) {
    const doneLabels: string[] = [];
    if (filterDone) doneLabels.push("Filters: PASS");
    if (hepaDone) doneLabels.push("HEPA: PASS");
    if (doorDone) doneLabels.push("Door: PASS");
    filtersHepaDoorBadgeLabel = `${doneLabels.join(" · ")} · pending`;
    filtersHepaDoorBadgeState = "neutral";
  }

  const particleBadgeLabel =
    particleDone && particles !== null
      ? `0.5 µm: ${particles.toLocaleString("en-US")} /m³ (${iso7Pass ? "ISO-7 PASS" : "ISO-7 FAIL"}${!volumeValid ? " · UNDER-SAMPLED" : ""})`
      : particleDone && !volumeValid
        ? "0.5 µm: UNDER-SAMPLED"
        : "0.5 µm Particles: pending";

  const hepaDiffuserFlags: string[] = [];
  if (leakAlert) {
    hepaDiffuserFlags.push(
      `HEPA GASKET LEAK (${leakPct !== null ? `${leakPct.toFixed(3)}%` : ">0.01%"})`,
    );
  }
  if (velAlert) {
    hepaDiffuserFlags.push(
      `LOW FACE VEL (${faceVel !== null ? `${faceVel.toFixed(2)} m/s` : "low"})`,
    );
  }
  if (hepaDone && !scanSpeedValid) {
    hepaDiffuserFlags.push("SCAN TOO FAST");
  }

  const badges: StatusBadge[] = [
    {
      label: ahuStandby
        ? "AHU: SAFE STANDBY (Hold Tag)"
        : manometerZeroed
          ? "Manometer: ZEROED (0.0 Pa ref)"
          : "Manometer: Unverified",
      state: scopeState,
    },
    {
      label: reversalAlert
        ? `Cascade: REVERSED (${formatSignedPa(dpSA)})`
        : cascadeDone && !cascadePass
          ? `Cascade: LOW ΔP (${formatSignedPa(dpSA)} / ${formatSignedPa(dpAC)})`
          : cascadeDone
            ? `Cascade: PASS (${formatSignedPa(dpSA)} / ${formatSignedPa(dpAC)})`
            : "3-Zone Cascade: pending",
      state: cascadeState,
    },
    {
      label: filtersHepaDoorBadgeLabel,
      state: filtersHepaDoorBadgeState,
    },
    {
      label: particleBadgeLabel,
      state: particleState,
    },
  ];

  const svg = (
    <>
      <desc>
        {`3-zone cleanroom positive-pressure cascade floorplan (ISO-7 Suite, Airlock, Corridor), HEPA/prefilter static-pressure loading gauge, and 0.5 µm particle-count bar vs. ISO-7 threshold. ${badges.map((b) => b.label).join(". ")}.`}
      </desc>
      {/* Theme-adaptive backdrop overriding light frame default */}
      <rect
        x="1"
        y="1"
        width="638"
        height="218"
        rx="8"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />

      {/* Top card: 3-Zone Cleanroom Floorplan */}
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
        3-Zone Cleanroom Cascade (ISO-7 Suite → Airlock → Corridor)
      </text>
      <text
        x="616"
        y="24"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(scopeState)}
      >
        {ahuStandby
          ? "AHU SAFE STANDBY · HOLD TAG"
          : manometerZeroed
            ? "MANOMETER ZEROED (0.0 Pa REF)"
            : "ZERO MANOMETER FIRST"}
      </text>

      {/* Zone 1: ISO-7 Suite */}
      <rect
        x="24"
        y="34"
        width="204"
        height="68"
        rx="5"
        fill={themeFill(suiteZoneState)}
        stroke={wave16Stroke(suiteZoneState)}
        strokeWidth="1.5"
      />
      {/* Terminal HEPA diffuser bar inside Suite */}
      <rect
        x="34"
        y="39"
        width="184"
        height="15"
        rx="3"
        fill={
          leakAlert
            ? "var(--alert-bg)"
            : velAlert || (hepaDone && !scanSpeedValid)
              ? "var(--warn-bg)"
              : hepaDone
                ? "var(--ok-bg)"
                : "var(--paper)"
        }
        stroke={
          leakAlert
            ? "var(--legend-secondary)"
            : velAlert || (hepaDone && !scanSpeedValid)
              ? "var(--warn-border)"
              : hepaDone
                ? "var(--pine)"
                : "var(--graph-border)"
        }
        strokeWidth="1.2"
      />
      <text
        x="126"
        y="49.5"
        textAnchor="middle"
        fontSize="8"
        fontWeight="700"
        fill={
          leakAlert
            ? "var(--alert-ink)"
            : velAlert || (hepaDone && !scanSpeedValid)
              ? "var(--warn-ink)"
              : hepaDone
                ? "var(--ok-ink)"
                : "var(--muted)"
        }
      >
        {hepaDiffuserFlags.length > 0
          ? hepaDiffuserFlags.join(" · ")
          : hepaDone
            ? `H14 HEPA PASS (${faceVel !== null ? `${faceVel.toFixed(2)} m/s` : "OK"})`
            : "Terminal H14 HEPA Diffuser"}
      </text>
      <text
        x="126"
        y="70"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        ISO-7 Suite
      </text>
      <text
        x="126"
        y="86"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="600"
        fill={themeInk(suiteZoneState)}
      >
        {suiteVsCorr !== null
          ? `Suite vs Corr: ${formatSignedPa(suiteVsCorr)}`
          : "Suite pressure: pending"}
      </text>

      {/* Connector 1: ISO-7 Suite <-> Airlock */}
      <line
        x1="234"
        y1="62"
        x2="282"
        y2="62"
        stroke={
          dpSA === null
            ? "var(--graph-border)"
            : dpSA < 0
              ? "var(--legend-secondary)"
              : dpSA < 12
                ? "var(--warn-ink)"
                : "var(--pine)"
        }
        strokeWidth="2.2"
      />
      {dpSA !== null && dpSA < 0 ? (
        <polygon points="232,62 241,57 241,67" fill="var(--legend-secondary)" />
      ) : (
        <polygon
          points="284,62 275,57 275,67"
          fill={
            dpSA === null
              ? "var(--graph-border)"
              : dpSA < 12
                ? "var(--warn-ink)"
                : "var(--pine)"
          }
        />
      )}
      <text
        x="258"
        y="53"
        textAnchor="middle"
        fontSize="7.5"
        fontWeight="700"
        fill={
          dpSA !== null && dpSA < 0
            ? "var(--alert-ink)"
            : dpSA !== null && dpSA < 12
              ? "var(--warn-ink)"
              : "var(--muted)"
        }
      >
        {dpSA !== null && dpSA < 0
          ? "REVERSED!"
          : dpSA !== null && dpSA < 12
            ? "LOW ΔP"
            : "≥ +12 Pa"}
      </text>
      <rect
        x="232"
        y="71"
        width="52"
        height="18"
        rx="4"
        fill={themeFill(cascadeState)}
        stroke={wave16Stroke(cascadeState)}
        strokeWidth="1.2"
      />
      <text
        x="258"
        y="83"
        textAnchor="middle"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(cascadeState)}
      >
        {formatSignedPa(dpSA)}
      </text>

      {/* Zone 2: Gowning Airlock */}
      <rect
        x="288"
        y="34"
        width="148"
        height="68"
        rx="5"
        fill={themeFill(airlockZoneState)}
        stroke={wave16Stroke(airlockZoneState)}
        strokeWidth="1.5"
      />
      <text
        x="362"
        y="51"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Gowning Airlock
      </text>
      <text
        x="362"
        y="66"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="600"
        fill={themeInk(airlockZoneState)}
      >
        {dpAC !== null
          ? `Airlock: ${formatSignedPa(dpAC)}`
          : "Airlock: pending"}
      </text>
      <rect
        x="298"
        y="74"
        width="128"
        height="20"
        rx="3"
        fill={
          doorFail
            ? "var(--alert-bg)"
            : doorDone
              ? "var(--ok-bg)"
              : "var(--paper)"
        }
        stroke={
          doorFail
            ? "var(--legend-secondary)"
            : doorDone
              ? "var(--pine)"
              : "var(--graph-border)"
        }
        strokeWidth="1.2"
      />
      <text
        x="362"
        y="87"
        textAnchor="middle"
        fontSize="8"
        fontWeight="700"
        fill={
          doorFail
            ? "var(--alert-ink)"
            : doorDone
              ? "var(--ok-ink)"
              : "var(--muted)"
        }
      >
        {doorFail
          ? "DOOR INTERLOCK FAIL!"
          : doorDone
            ? "Door Seal & Lock PASS"
            : "Door interlock pending"}
      </text>

      {/* Connector 2: Airlock <-> Corridor */}
      <line
        x1="442"
        y1="62"
        x2="490"
        y2="62"
        stroke={
          dpAC === null
            ? "var(--graph-border)"
            : dpAC < 0
              ? "var(--legend-secondary)"
              : dpAC < 12
                ? "var(--warn-ink)"
                : "var(--pine)"
        }
        strokeWidth="2.2"
      />
      {dpAC !== null && dpAC < 0 ? (
        <polygon points="440,62 449,57 449,67" fill="var(--legend-secondary)" />
      ) : (
        <polygon
          points="492,62 483,57 483,67"
          fill={
            dpAC === null
              ? "var(--graph-border)"
              : dpAC < 12
                ? "var(--warn-ink)"
                : "var(--pine)"
          }
        />
      )}
      <text
        x="466"
        y="53"
        textAnchor="middle"
        fontSize="7.5"
        fontWeight="700"
        fill={
          dpAC !== null && dpAC < 0
            ? "var(--alert-ink)"
            : dpAC !== null && dpAC < 12
              ? "var(--warn-ink)"
              : "var(--muted)"
        }
      >
        {dpAC !== null && dpAC < 0
          ? "REVERSED!"
          : dpAC !== null && dpAC < 12
            ? "LOW ΔP"
            : "≥ +12 Pa"}
      </text>
      <rect
        x="440"
        y="71"
        width="52"
        height="18"
        rx="4"
        fill={themeFill(cascadeState)}
        stroke={wave16Stroke(cascadeState)}
        strokeWidth="1.2"
      />
      <text
        x="466"
        y="83"
        textAnchor="middle"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(cascadeState)}
      >
        {formatSignedPa(dpAC)}
      </text>

      {/* Zone 3: Corridor (Ref) */}
      <rect
        x="496"
        y="34"
        width="120"
        height="68"
        rx="5"
        fill="var(--wash)"
        stroke="var(--graph-border)"
        strokeWidth="1.4"
      />
      <text
        x="556"
        y="54"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Corridor
      </text>
      <text
        x="556"
        y="70"
        textAnchor="middle"
        fontSize="8.5"
        fill="var(--muted)"
      >
        0.0 Pa ambient ref
      </text>
      <text
        x="556"
        y="88"
        textAnchor="middle"
        fontSize="8"
        fontWeight={reversalAlert ? "700" : "400"}
        fill={reversalAlert ? "var(--alert-ink)" : "var(--muted)"}
      >
        {reversalAlert ? "Exhaust reversal!" : "Unclassified zone"}
      </text>

      {/* Bottom-left card: Prefilter & HEPA Static-Pressure Loading Gauge */}
      <rect
        x="14"
        y="118"
        width="304"
        height="92"
        rx="6"
        fill={themeFill(filterCardState)}
        stroke={wave16Stroke(filterCardState)}
        strokeWidth="1.4"
      />
      <text
        x="24"
        y="132"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        HEPA &amp; Prefilter Static-Pressure Loading
      </text>

      {/* Prefilter gauge */}
      <text
        x="24"
        y="147"
        fontSize="8.5"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        MERV-13 Prefilter (cap 250 Pa)
      </text>
      <text
        x="306"
        y="147"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={prefilterAlert ? "var(--alert-ink)" : "var(--graph-text)"}
      >
        {prefilterDp !== null
          ? `${prefilterDp.toFixed(1)} Pa${prefilterAlert ? " LOADED!" : ""}`
          : "—"}
      </text>
      <rect
        x={filterBarX}
        y="152"
        width={filterBarW}
        height="12"
        rx="3"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1"
      />
      {prefilterDp !== null && (
        <rect
          x={filterBarX}
          y="153"
          width={Math.max(3, preFillW).toFixed(1)}
          height="10"
          rx="2"
          fill={prefilterAlert ? "var(--legend-secondary)" : "var(--pine)"}
        />
      )}
      <line
        x1={preLimitX.toFixed(1)}
        y1="149"
        x2={preLimitX.toFixed(1)}
        y2="167"
        stroke="var(--paper)"
        strokeWidth="3.2"
      />
      <line
        x1={preLimitX.toFixed(1)}
        y1="149"
        x2={preLimitX.toFixed(1)}
        y2="167"
        stroke="var(--warn-ink)"
        strokeWidth="1.6"
        strokeDasharray="2 2"
      />

      {/* Terminal HEPA gauge */}
      <text
        x="24"
        y="180"
        fontSize="8.5"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        Terminal H14 HEPA (cap 350 Pa)
      </text>
      <text
        x="306"
        y="180"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={
          hepaDpAlert || leakAlert ? "var(--alert-ink)" : "var(--graph-text)"
        }
      >
        {hepaDp !== null
          ? `${hepaDp.toFixed(1)} Pa${leakPct !== null ? ` · ${leakPct.toFixed(3)}%` : ""}`
          : "—"}
      </text>
      <rect
        x={filterBarX}
        y="185"
        width={filterBarW}
        height="12"
        rx="3"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1"
      />
      {hepaDp !== null && (
        <rect
          x={filterBarX}
          y="186"
          width={Math.max(3, hepaFillW).toFixed(1)}
          height="10"
          rx="2"
          fill={
            hepaDpAlert || leakAlert
              ? "var(--legend-secondary)"
              : "var(--legend-tertiary)"
          }
        />
      )}
      <line
        x1={hepaLimitX.toFixed(1)}
        y1="182"
        x2={hepaLimitX.toFixed(1)}
        y2="200"
        stroke="var(--paper)"
        strokeWidth="3.2"
      />
      <line
        x1={hepaLimitX.toFixed(1)}
        y1="182"
        x2={hepaLimitX.toFixed(1)}
        y2="200"
        stroke="var(--warn-ink)"
        strokeWidth="1.6"
        strokeDasharray="2 2"
      />

      {/* Bottom-right card: 0.5 um Particle-Count Bar vs ISO-7 Threshold */}
      <rect
        x="328"
        y="118"
        width="298"
        height="92"
        rx="6"
        fill={themeFill(particleState)}
        stroke={wave16Stroke(particleState)}
        strokeWidth="1.4"
      />
      <text
        x="338"
        y="132"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        0.5 µm Particle Count vs. ISO-7 Limit
      </text>
      <text
        x="616"
        y="132"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(particleState)}
      >
        {!particleDone
          ? "pending"
          : !volumeValid
            ? "UNDER-SAMPLED"
            : iso7Pass
              ? "ISO-7 PASS"
              : "EXCEEDANCE!"}
      </text>

      {/* Particle count bar */}
      <rect
        x={ptBarX}
        y="142"
        width={ptBarW}
        height="18"
        rx="3"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1"
      />
      {particles !== null && (
        <rect
          x={ptBarX}
          y="143"
          width={Math.max(4, ptFillW).toFixed(1)}
          height="16"
          rx="2"
          fill={iso7Pass ? "var(--pine)" : "var(--legend-secondary)"}
        />
      )}
      {/* ISO-7 threshold marker (352,000 /m3) with paper halo & external ticks */}
      <line
        x1={iso7CapX.toFixed(1)}
        y1="137"
        x2={iso7CapX.toFixed(1)}
        y2="165"
        stroke="var(--paper)"
        strokeWidth="3.2"
      />
      <line
        x1={iso7CapX.toFixed(1)}
        y1="137"
        x2={iso7CapX.toFixed(1)}
        y2="165"
        stroke="var(--warn-ink)"
        strokeWidth="1.6"
        strokeDasharray="3 2"
      />
      <text
        x={(iso7CapX + 4).toFixed(1)}
        y="173"
        fontSize="8"
        fontWeight="700"
        fill="var(--warn-ink)"
      >
        352,000 /m³ ISO-7 cap
      </text>
      <text x="616" y="173" textAnchor="end" fontSize="8" fill="var(--muted)">
        900k
      </text>

      <text
        x="338"
        y="191"
        fontSize="10.5"
        fontWeight="700"
        fill={themeInk(particleState)}
      >
        {particles !== null
          ? `${particles.toLocaleString("en-US")} particles/m³`
          : "0.5 µm count: pending sweep"}
      </text>
      <text
        x="338"
        y="203"
        fontSize="8"
        fill={particleDone && !volumeValid ? "var(--warn-ink)" : "var(--muted)"}
      >
        {ahuStandby
          ? "AHU dampers/blower in safe standby"
          : particleDone && volumeValid
            ? "Particle sweep complete — park AHU safe before sign-off"
            : particleDone && !volumeValid
              ? "UNDER-SAMPLED (< 10 L) — re-run ≥ 10 L sweep"
              : "Run ≥ 10 L sweep & park AHU safe before sign-off"}
      </text>
    </>
  );

  return {
    heading:
      "Synthetic 3-zone cleanroom cascade, HEPA loading & 0.5 µm particle schematic",
    caption:
      "Displays the 3-zone cleanroom floorplan (ISO-7 Suite → Airlock → Corridor) with directional airflow arrows and ΔP badges, prefilter/HEPA static-pressure loading gauges, and 0.5 µm particle count against the 352,000 /m³ ISO-7 ceiling.",
    badges,
    svg,
  };
}
