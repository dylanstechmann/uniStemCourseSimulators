import type { BenchRun } from "../../types";
import {
  latestActionEntry,
  panelMap,
  type BadgeState,
  type SchematicView,
  type StatusBadge,
} from "./shared";

function themeFill(state: BadgeState): string {
  if (state === "ok") return "var(--ok-bg)";
  if (state === "warn") return "var(--warn-bg)";
  if (state === "alert") return "var(--alert-bg)";
  return "var(--wash)";
}

function themeStroke(state: BadgeState): string {
  if (state === "ok") return "var(--pine)";
  if (state === "warn") return "var(--warn-border)";
  if (state === "alert") return "var(--red)";
  return "var(--graph-border)";
}

function themeInk(state: BadgeState): string {
  if (state === "ok") return "var(--ok-ink)";
  if (state === "warn") return "var(--warn-ink)";
  if (state === "alert") return "var(--alert-ink)";
  return "var(--muted)";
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
  const ocvRaw = bench.get("4S cell OCV & balance") ?? "not scanned";
  const tcRaw = bench.get("Thermocouple continuity") ?? "not checked";
  const eisRaw = bench.get("EIS Nyquist sweep (0.1 Hz–10 kHz)") ?? "not swept";
  const pulseRaw = bench.get("1C reference discharge pulse") ?? "not run";
  const ceRaw = bench.get("Capacity retention & CE audit") ?? "not audited";

  const interlockVerified = interlockRaw.startsWith("VERIFIED");
  const loadParked = interlockRaw.startsWith("PARKED SAFE");
  const boundaryState: BadgeState =
    interlockVerified || loadParked ? "ok" : "warn";

  const ocvEntry = latestActionEntry(run.log, "scan_four_cell_ocv_balance");
  const tcEntry = latestActionEntry(run.log, "check_thermocouple_continuity");
  const eisEntry = latestActionEntry(run.log, "run_eis_sweep");
  const pulseEntry = latestActionEntry(run.log, "run_1c_discharge_pulse");
  const ceEntry = latestActionEntry(
    run.log,
    "audit_coulombic_efficiency_retention",
  );

  const ocvData = ocvEntry?.events.find((e) => e.kind === "readout")?.data;
  const tcData = tcEntry?.events.find((e) => e.kind === "readout")?.data;
  const eisData = eisEntry?.events.find((e) => e.kind === "readout")?.data;
  const pulseData = pulseEntry?.events.find((e) => e.kind === "readout")?.data;
  const ceData = ceEntry?.events.find((e) => e.kind === "readout")?.data;

  // 4-cell OCV balance
  const ocvDone = ocvRaw !== "not scanned" || ocvData !== undefined;
  const cellVoltages: number[] | null = Array.isArray(ocvData?.cell_voltages_v)
    ? ocvData.cell_voltages_v.map((v: unknown) => Number(v) || 0)
    : (() => {
        const matches = [...ocvRaw.matchAll(/C\d\s+(\d+(?:\.\d+)?)\s*V/g)];
        return matches.length === 4 ? matches.map((m) => Number(m[1])) : null;
      })();
  const spreadMv =
    typeof ocvData?.spread_mv === "number"
      ? ocvData.spread_mv
      : (() => {
          const m = ocvRaw.match(/spread\s+(\d+(?:\.\d+)?)\s*mV/);
          return m ? Number(m[1]) : null;
        })();
  const balancePass =
    typeof ocvData?.balance_pass === "boolean"
      ? ocvData.balance_pass
      : ocvRaw.includes("PASS");
  const balanceAlert = ocvDone && !balancePass;
  const balanceState: BadgeState = !ocvDone
    ? "neutral"
    : balanceAlert
      ? "alert"
      : "ok";

  // Thermocouple continuity
  const tcDone = tcRaw !== "not checked" || tcData !== undefined;
  const tcPass =
    typeof tcData?.tc_pass === "boolean"
      ? tcData.tc_pass
      : tcRaw.includes("PASS");
  const tcOpenChannel =
    typeof tcData?.open_channel === "string"
      ? tcData.open_channel
      : (() => {
          const m = tcRaw.match(/OPEN CIRCUIT on (Cell \d)/);
          return m ? m[1] : null;
        })();
  const tcAlert = tcDone && !tcPass;

  // EIS Randles Nyquist parameters & points
  const eisDone = eisRaw !== "not swept" || eisData !== undefined;
  const rSMohm =
    typeof eisData?.r_s_mohm === "number"
      ? eisData.r_s_mohm
      : (() => {
          const m = eisRaw.match(/R_s\s+(\d+(?:\.\d+)?)\s*mΩ/);
          return m ? Number(m[1]) : null;
        })();
  const rCtMohm =
    typeof eisData?.r_ct_mohm === "number"
      ? eisData.r_ct_mohm
      : (() => {
          const m = eisRaw.match(/R_ct\s+(\d+(?:\.\d+)?)\s*mΩ/);
          return m ? Number(m[1]) : null;
        })();
  const ohmicAlert =
    typeof eisData?.ohmic_alert === "boolean"
      ? eisData.ohmic_alert
      : eisRaw.includes("OHMIC RISE");
  const ctAlert =
    typeof eisData?.ct_alert === "boolean"
      ? eisData.ct_alert
      : eisRaw.includes("HIGH R_ct");
  const ampAlert =
    typeof eisData?.amplitude_alert === "boolean"
      ? eisData.amplitude_alert
      : eisRaw.includes("NONLINEAR");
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
          const rec = pt as Record<string, unknown>;
          return {
            freq_hz: Number(rec.freq_hz) || 0,
            z_real_mohm: Number(rec.z_real_mohm) || 0,
            z_neg_imag_mohm: Number(rec.z_neg_imag_mohm) || 0,
          };
        })
        .filter((pt) => pt.z_real_mohm > 0)
    : null;

  // 1C discharge pulse & capacity-retention / CE
  const pulseDone = pulseRaw !== "not run" || pulseData !== undefined;
  const interlockTripped =
    typeof pulseData?.interlock_tripped === "boolean"
      ? pulseData.interlock_tripped
      : pulseRaw.includes("INTERLOCK TRIP");
  const earlyCutoff =
    typeof pulseData?.early_cutoff === "boolean"
      ? pulseData.early_cutoff
      : pulseRaw.includes("EARLY CUTOFF");
  const sagAlert =
    typeof pulseData?.sag_alert === "boolean"
      ? pulseData.sag_alert
      : pulseRaw.includes("HIGH SAG");

  const ceDone = ceRaw !== "not audited" || ceData !== undefined;
  const retentionPct =
    typeof ceData?.capacity_retention_pct === "number"
      ? ceData.capacity_retention_pct
      : (() => {
          const m = ceRaw.match(/retention\s+(\d+(?:\.\d+)?)%/);
          return m ? Number(m[1]) : null;
        })();
  const cePct =
    typeof ceData?.coulombic_eff_pct === "number"
      ? ceData.coulombic_eff_pct
      : (() => {
          const m = ceRaw.match(/CE\s+(\d+(?:\.\d+)?)%/);
          return m ? Number(m[1]) : null;
        })();
  const retentionPass =
    typeof ceData?.retention_pass === "boolean"
      ? ceData.retention_pass
      : retentionPct !== null
        ? retentionPct >= 92.0
        : false;
  const cePass =
    typeof ceData?.ce_pass === "boolean"
      ? ceData.ce_pass
      : cePct !== null
        ? cePct >= 99.0
        : false;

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
      ? retentionPass && cePass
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

  const maxPtReal = nyquistPoints
    ? Math.max(...nyquistPoints.map((p) => p.z_real_mohm))
    : 0;
  const maxPtImag = nyquistPoints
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
      label: tcAlert
        ? `TC: OPEN CIRCUIT (${tcOpenChannel ?? "Fault"})`
        : balanceAlert
          ? `4S OCV: IMBALANCED (${spreadMv !== null ? `${spreadMv.toFixed(1)} mV` : "high"})`
          : ocvDone || tcDone
            ? `Cells & TCs: PASS${spreadMv !== null ? ` (${spreadMv.toFixed(1)} mV)` : ""}`
            : "Cells & TCs: pending",
      state:
        tcAlert || balanceAlert
          ? "alert"
          : ocvDone || tcDone
            ? "ok"
            : "neutral",
    },
    {
      label: ohmicAlert
        ? `EIS: R_s ${rSMohm !== null ? `${rSMohm.toFixed(1)} mΩ` : "HIGH"} (OHMIC RISE)`
        : ctAlert
          ? `EIS: R_ct ${rCtMohm !== null ? `${rCtMohm.toFixed(1)} mΩ` : "HIGH"} (POLARIZATION)`
          : eisDone && rSMohm !== null && rCtMohm !== null
            ? `EIS: R_s ${rSMohm.toFixed(1)} · R_ct ${rCtMohm.toFixed(1)} mΩ (PASS)`
            : "EIS Nyquist: pending",
      state: eisState,
    },
    {
      label: interlockTripped
        ? "1C Pulse: INTERLOCK TRIP (0 A)"
        : ceDone && retentionPct !== null
          ? `Retention: ${retentionPct.toFixed(1)}%${cePct !== null ? ` · CE ${cePct.toFixed(2)}%` : ""} (${retentionPass && cePass ? "PASS" : "ALERT"})`
          : pulseDone && earlyCutoff
            ? "1C Pulse: EARLY 3.0 V CUTOFF"
            : "Pulse & Retention: pending",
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
        stroke={themeStroke(eisState)}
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
        {rSMohm !== null && rCtMohm !== null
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
                stroke={ohmicAlert ? "var(--red)" : "var(--pine)"}
                strokeWidth="1.2"
                strokeDasharray="3 2"
              />
              <circle
                cx={sx(rSMohm).toFixed(1)}
                cy={plotY + plotH}
                r="3.4"
                fill={ohmicAlert ? "var(--red)" : "var(--pine)"}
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
                stroke={ctAlert ? "var(--red)" : "var(--legend-tertiary)"}
                strokeWidth="1.2"
                strokeDasharray="3 2"
              />
              <circle
                cx={sx(rSMohm + rCtMohm).toFixed(1)}
                cy={plotY + plotH}
                r="3.4"
                fill={ctAlert ? "var(--red)" : "var(--legend-tertiary)"}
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
            stroke={ohmicAlert || ctAlert ? "var(--red)" : "var(--pine)"}
            strokeWidth="2.1"
          />
          {nyquistPoints.map((pt, idx) => (
            <circle
              key={idx}
              cx={sx(pt.z_real_mohm).toFixed(1)}
              cy={sy(pt.z_neg_imag_mohm).toFixed(1)}
              r="2.6"
              fill={ohmicAlert || ctAlert ? "var(--red)" : "var(--pine)"}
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
        stroke={themeStroke(balanceState)}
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
          v === null ? "var(--wash)" : isLowCell ? "var(--red)" : "var(--pine)";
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
        stroke={themeStroke(thermalState)}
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
        stroke={themeStroke(retentionState)}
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
        {cePct !== null
          ? `CE ${cePct.toFixed(2)}% (≥99%)`
          : earlyCutoff
            ? "Early 3.0 V Cutoff"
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
  const cascadeRaw = bench.get("3-zone pressure cascade") ?? "not scanned";
  const filterRaw = bench.get("Prefilter & HEPA static ΔP") ?? "not read";
  const hepaRaw = bench.get("HEPA face vel & perimeter leak") ?? "not scanned";
  const particleRaw = bench.get("0.5 µm optical particle sweep") ?? "not swept";
  const doorRaw = bench.get("Airlock door seal & interlock") ?? "not inspected";

  const manometerZeroed = scopeRaw.startsWith("ZEROED");
  const ahuStandby = scopeRaw.startsWith("AHU SAFE STANDBY");
  const scopeState: BadgeState = manometerZeroed || ahuStandby ? "ok" : "warn";

  const cascadeEntry = latestActionEntry(run.log, "scan_zone_pressure_cascade");
  const filterEntry = latestActionEntry(
    run.log,
    "read_filter_static_pressure_drops",
  );
  const hepaEntry = latestActionEntry(
    run.log,
    "scan_hepa_face_and_perimeter_leak",
  );
  const particleEntry = latestActionEntry(
    run.log,
    "sweep_optical_particle_counter",
  );
  const doorEntry = latestActionEntry(
    run.log,
    "inspect_door_seal_and_interlock",
  );

  const cascadeData = cascadeEntry?.events.find(
    (e) => e.kind === "readout",
  )?.data;
  const filterData = filterEntry?.events.find(
    (e) => e.kind === "readout",
  )?.data;
  const hepaData = hepaEntry?.events.find((e) => e.kind === "readout")?.data;
  const particleData = particleEntry?.events.find(
    (e) => e.kind === "readout",
  )?.data;
  const doorData = doorEntry?.events.find((e) => e.kind === "readout")?.data;

  // 3-zone cascade pressures
  const cascadeDone = cascadeRaw !== "not scanned" || cascadeData !== undefined;
  const dpSA =
    typeof cascadeData?.dp_suite_to_airlock_pa === "number"
      ? cascadeData.dp_suite_to_airlock_pa
      : (() => {
          const m = cascadeRaw.match(
            /Suite→Airlock\s*([+-]?\d+(?:\.\d+)?)\s*Pa/,
          );
          return m ? Number(m[1]) : null;
        })();
  const dpAC =
    typeof cascadeData?.dp_airlock_to_corridor_pa === "number"
      ? cascadeData.dp_airlock_to_corridor_pa
      : (() => {
          const m = cascadeRaw.match(
            /Airlock→Corridor\s*([+-]?\d+(?:\.\d+)?)\s*Pa/,
          );
          return m ? Number(m[1]) : null;
        })();
  const suiteVsCorr =
    typeof cascadeData?.suite_vs_corridor_pa === "number"
      ? cascadeData.suite_vs_corridor_pa
      : dpSA !== null && dpAC !== null
        ? Number((dpSA + dpAC).toFixed(1))
        : null;
  const reversalAlert =
    typeof cascadeData?.reversal_alert === "boolean"
      ? cascadeData.reversal_alert
      : (dpSA !== null && dpSA < 0) ||
        (dpAC !== null && dpAC < 0) ||
        cascadeRaw.includes("REVERSAL");
  const cascadePass =
    typeof cascadeData?.cascade_pass === "boolean"
      ? cascadeData.cascade_pass
      : cascadeRaw.includes("PASS");
  const cascadeState: BadgeState = !cascadeDone
    ? "neutral"
    : reversalAlert
      ? "alert"
      : cascadePass
        ? "ok"
        : "warn";

  // Filter static pressure drops
  const filterDone = filterRaw !== "not read" || filterData !== undefined;
  const prefilterDp =
    typeof filterData?.prefilter_dp_pa === "number"
      ? filterData.prefilter_dp_pa
      : (() => {
          const m = filterRaw.match(/Prefilter\s+(\d+(?:\.\d+)?)\s*Pa/);
          return m ? Number(m[1]) : null;
        })();
  const hepaDp =
    typeof filterData?.hepa_dp_pa === "number"
      ? filterData.hepa_dp_pa
      : (() => {
          const m = filterRaw.match(/HEPA\s+(\d+(?:\.\d+)?)\s*Pa/);
          return m ? Number(m[1]) : null;
        })();
  const prefilterAlert =
    typeof filterData?.prefilter_alert === "boolean"
      ? filterData.prefilter_alert
      : (prefilterDp !== null && prefilterDp > 250) ||
        filterRaw.includes("PREFILTER LOADED");
  const hepaDpAlert =
    typeof filterData?.hepa_dp_alert === "boolean"
      ? filterData.hepa_dp_alert
      : (hepaDp !== null && hepaDp > 350) || filterRaw.includes("HEPA LOADED");

  // HEPA face velocity & perimeter leak
  const hepaDone = hepaRaw !== "not scanned" || hepaData !== undefined;
  const faceVel =
    typeof hepaData?.face_velocity_m_s === "number"
      ? hepaData.face_velocity_m_s
      : (() => {
          const m = hepaRaw.match(/face vel\s+(\d+(?:\.\d+)?)\s*m\/s/);
          return m ? Number(m[1]) : null;
        })();
  const leakPct =
    typeof hepaData?.perimeter_leak_pct === "number"
      ? hepaData.perimeter_leak_pct
      : (() => {
          const m = hepaRaw.match(/perimeter leak\s+(\d+(?:\.\d+)?)%/);
          return m ? Number(m[1]) : null;
        })();
  const leakAlert =
    typeof hepaData?.leak_alert === "boolean"
      ? hepaData.leak_alert
      : (leakPct !== null && leakPct > 0.01) || hepaRaw.includes("GASKET LEAK");
  const velAlert =
    typeof hepaData?.velocity_alert === "boolean"
      ? hepaData.velocity_alert
      : (faceVel !== null && (faceVel < 0.36 || faceVel > 0.54)) ||
        hepaRaw.includes("LOW FACE VEL");

  // Door seal & interlock
  const doorDone = doorRaw !== "not inspected" || doorData !== undefined;
  const doorPass =
    typeof doorData?.door_pass === "boolean"
      ? doorData.door_pass
      : doorRaw.includes("(PASS)");
  const doorFail = doorDone && !doorPass;

  // 0.5 um particles
  const particleDone =
    particleRaw !== "not swept" || particleData !== undefined;
  const particles =
    typeof particleData?.particles_05_per_m3 === "number"
      ? particleData.particles_05_per_m3
      : (() => {
          const m = particleRaw.match(/([\d,]+)\s*\/m³/);
          return m ? Number(m[1].replace(/,/g, "")) : null;
        })();
  const iso7Pass =
    typeof particleData?.iso7_pass === "boolean"
      ? particleData.iso7_pass
      : particles !== null
        ? particles <= 352000
        : false;
  const particleState: BadgeState = !particleDone
    ? "neutral"
    : iso7Pass
      ? "ok"
      : "alert";

  const filterCardState: BadgeState =
    prefilterAlert || hepaDpAlert || leakAlert
      ? "alert"
      : velAlert
        ? "warn"
        : filterDone || hepaDone
          ? "ok"
          : "neutral";

  const suiteZoneState: BadgeState =
    reversalAlert || leakAlert
      ? "alert"
      : velAlert || (cascadeDone && !cascadePass)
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
      label: leakAlert
        ? `HEPA: GASKET LEAK (${leakPct !== null ? `${leakPct.toFixed(3)}%` : ">0.01%"})`
        : prefilterAlert
          ? `Prefilter: LOADED (${prefilterDp !== null ? `${prefilterDp.toFixed(0)} Pa` : ">250 Pa"})`
          : doorFail
            ? "Airlock Door: INTERLOCK FAIL"
            : filterDone || hepaDone || doorDone
              ? "Filters, HEPA & Door: PASS"
              : "Filters & Door: pending",
      state:
        leakAlert || prefilterAlert || doorFail
          ? "alert"
          : velAlert
            ? "warn"
            : filterDone || hepaDone || doorDone
              ? "ok"
              : "neutral",
    },
    {
      label:
        particleDone && particles !== null
          ? `0.5 µm: ${particles.toLocaleString("en-US")} /m³ (${iso7Pass ? "ISO-7 PASS" : "ISO-7 FAIL"})`
          : "0.5 µm Particles: pending",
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
        stroke={themeStroke(suiteZoneState)}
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
            : velAlert
              ? "var(--warn-bg)"
              : hepaDone
                ? "var(--ok-bg)"
                : "var(--paper)"
        }
        stroke={
          leakAlert
            ? "var(--red)"
            : velAlert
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
            : velAlert
              ? "var(--warn-ink)"
              : hepaDone
                ? "var(--ok-ink)"
                : "var(--muted)"
        }
      >
        {leakAlert
          ? `HEPA GASKET LEAK (${leakPct?.toFixed(3)}%)`
          : velAlert
            ? `LOW HEPA VEL (${faceVel?.toFixed(2)} m/s)`
            : hepaDone
              ? `H14 HEPA PASS (${faceVel?.toFixed(2)} m/s)`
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
            : reversalAlert
              ? "var(--red)"
              : dpSA < 12
                ? "var(--warn-ink)"
                : "var(--pine)"
        }
        strokeWidth="2.2"
      />
      {dpSA !== null && dpSA < 0 ? (
        <polygon points="232,62 241,57 241,67" fill="var(--red)" />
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
          reversalAlert
            ? "var(--alert-ink)"
            : dpSA !== null && dpSA < 12
              ? "var(--warn-ink)"
              : "var(--muted)"
        }
      >
        {reversalAlert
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
        stroke={themeStroke(cascadeState)}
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
        stroke={themeStroke(airlockZoneState)}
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
            ? "var(--red)"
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
              ? "var(--red)"
              : dpAC < 12
                ? "var(--warn-ink)"
                : "var(--pine)"
        }
        strokeWidth="2.2"
      />
      {dpAC !== null && dpAC < 0 ? (
        <polygon points="440,62 449,57 449,67" fill="var(--red)" />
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
        fill={dpAC !== null && dpAC < 12 ? "var(--warn-ink)" : "var(--muted)"}
      >
        {dpAC !== null && dpAC < 12 ? "LOW ΔP" : "≥ +12 Pa"}
      </text>
      <rect
        x="440"
        y="71"
        width="52"
        height="18"
        rx="4"
        fill={themeFill(cascadeState)}
        stroke={themeStroke(cascadeState)}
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
        stroke={themeStroke(filterCardState)}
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
          fill={prefilterAlert ? "var(--red)" : "var(--pine)"}
        />
      )}
      <line
        x1={preLimitX.toFixed(1)}
        y1="150"
        x2={preLimitX.toFixed(1)}
        y2="166"
        stroke="var(--warn-ink)"
        strokeWidth="1.4"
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
            hepaDpAlert || leakAlert ? "var(--red)" : "var(--legend-tertiary)"
          }
        />
      )}
      <line
        x1={hepaLimitX.toFixed(1)}
        y1="183"
        x2={hepaLimitX.toFixed(1)}
        y2="199"
        stroke="var(--warn-ink)"
        strokeWidth="1.4"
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
        stroke={themeStroke(particleState)}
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
        {!particleDone ? "pending" : iso7Pass ? "ISO-7 PASS" : "EXCEEDANCE!"}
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
          fill={iso7Pass ? "var(--pine)" : "var(--red)"}
        />
      )}
      {/* ISO-7 threshold marker (352,000 /m3) */}
      <line
        x1={iso7CapX.toFixed(1)}
        y1="138"
        x2={iso7CapX.toFixed(1)}
        y2="164"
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
      <text x="338" y="203" fontSize="8" fill="var(--muted)">
        {ahuStandby
          ? "AHU dampers/blower in safe standby"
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
