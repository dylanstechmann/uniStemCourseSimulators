import type { BenchRun } from "../../types";
import {
  adaptiveThemeStroke,
  booleanField,
  latestActionEntry,
  numericField,
  panelMap,
  parseFirstNumber,
  parseRegexNumber,
  stringField,
  themeFill,
  themeInk,
  type BadgeState,
  type SchematicView,
  type StatusBadge,
} from "./shared";

/* 1. DLS Nanoparticle Sizing & DLVO Stability Triage ------------------------ */

export function buildDlsColloidView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic DLS & zeta bench");
  const tempRow =
    bench.get("Cuvette temperature (Peltier)") ?? "ambient (not equilibrated)";
  const cuvetteRow = bench.get("Cuvette & solvent table") ?? "not checked";
  const dlsRow = bench.get("Primary DLS cumulants") ?? "not measured";
  const zetaRow = bench.get("Zeta potential & conductivity") ?? "not measured";
  const dilRow = bench.get("10× dilution diagnostic") ?? "not run";
  const filtRow = bench.get("0.45 µm filtration rescan") ?? "not run";
  const tsRow = bench.get("Time-series stability (0–10 min)") ?? "not run";
  const standbyRow = bench.get("Optical bench standby") ?? "idle";

  const tempEntry = latestActionEntry(run.log, "equilibrate_cuvette_temp");
  const tempEvent = tempEntry?.events.find((e) => e.kind === "info");
  const cuvetteEntry = latestActionEntry(
    run.log,
    "inspect_cuvette_and_solvent",
  );
  const cuvetteEvent = cuvetteEntry?.events.find((e) => e.kind === "info");
  const dlsEntry = latestActionEntry(run.log, "measure_dls_cumulants");
  const dlsEvent = dlsEntry?.events.find((e) => e.kind === "readout");
  const zetaEntry = latestActionEntry(run.log, "measure_zeta_and_conductivity");
  const zetaEvent = zetaEntry?.events.find((e) => e.kind === "readout");
  const dilEntry = latestActionEntry(run.log, "run_tenfold_dilution_check");
  const dilEvent = dilEntry?.events.find((e) => e.kind === "readout");
  const filtEntry = latestActionEntry(run.log, "run_filtration_and_rescan");
  const filtEvent = filtEntry?.events.find((e) => e.kind === "readout");
  const tsEntry = latestActionEntry(run.log, "run_time_series_stability_scan");
  const tsEvent = tsEntry?.events.find((e) => e.kind === "readout");
  const standbyEntry = latestActionEntry(run.log, "return_instrument_standby");
  const standbyEvent = standbyEntry?.events.find((e) => e.kind === "info");

  const tempOnTargetFlag = booleanField(tempEvent?.data, "on_target");
  const tempEquilOk =
    tempOnTargetFlag === true || tempRow.includes("(equilibrated)");
  const tempOffTarget =
    tempOnTargetFlag === false || tempRow.includes("off-target");
  const tempC =
    numericField(tempEvent?.data, "cuvette_temp_c") ??
    (tempEquilOk || tempOffTarget ? parseFirstNumber(tempRow) : null);

  const cuvetteVerified =
    booleanField(cuvetteEvent?.data, "cuvette_bubbles_clear") === true ||
    cuvetteRow.startsWith("verified");

  const dlsMeasured = dlsRow !== "not measured" || Boolean(dlsEvent);
  const zAvgNm =
    numericField(dlsEvent?.data, "z_avg_nm") ??
    parseRegexNumber(dlsRow, /Z-avg\s+(\d+(?:\.\d+)?)/i);
  const pdi =
    numericField(dlsEvent?.data, "pdi") ??
    parseRegexNumber(dlsRow, /PDI\s+(\d+(?:\.\d+)?)/i);
  const attenuatorPct =
    numericField(dlsEvent?.data, "attenuator_pct") ??
    parseRegexNumber(dlsRow, /atten\s+(\d+(?:\.\d+)?)%/i);
  const countRateKcps = numericField(dlsEvent?.data, "count_rate_kcps");
  const g2Intercept =
    numericField(dlsEvent?.data, "g2_intercept") ??
    parseRegexNumber(dlsRow, /β\s+(\d+(?:\.\d+)?)/);
  const secondaryPeakNm = numericField(dlsEvent?.data, "secondary_peak_nm");
  const countRateSpikes =
    booleanField(dlsEvent?.data, "count_rate_spikes") === true;
  const decayProfile = stringField(dlsEvent?.data, "decay_profile") ?? "";

  const zetaMeasured = zetaRow !== "not measured" || Boolean(zetaEvent);
  const zetaMv =
    numericField(zetaEvent?.data, "zeta_mv") ??
    parseRegexNumber(zetaRow, /ζ\s*=\s*(-?\d+(?:\.\d+)?)/);
  const condMsCm =
    numericField(zetaEvent?.data, "conductivity_ms_cm") ??
    parseRegexNumber(zetaRow, /(-?\d+(?:\.\d+)?)\s*mS\/cm/);
  const debyeNm =
    numericField(zetaEvent?.data, "debye_length_nm") ??
    parseRegexNumber(zetaRow, /κ⁻¹\s*=\s*(\d+(?:\.\d+)?)/);
  const dlvoStableFlag = booleanField(zetaEvent?.data, "dlvo_barrier_stable");

  const dilutionRun = dilRow !== "not run" || Boolean(dilEvent);
  const dilutedZAvg =
    numericField(dilEvent?.data, "diluted_z_avg_nm") ??
    parseRegexNumber(dilRow, /Z-avg\s+(\d+(?:\.\d+)?)/i);
  const multipleScatteringRelieved =
    dilutionRun &&
    (booleanField(dilEvent?.data, "multiple_scattering_relieved") === true ||
      dilRow.includes("(recovered)"));

  const filtrationRun = filtRow !== "not run" || Boolean(filtEvent);
  const filteredZAvg =
    numericField(filtEvent?.data, "filtered_z_avg_nm") ??
    parseRegexNumber(filtRow, /Z-avg\s+(\d+(?:\.\d+)?)/i);
  const dustCleared =
    filtrationRun &&
    (booleanField(filtEvent?.data, "dust_cleared") === true ||
      filtRow.includes("(dust cleared)"));

  const timeSeriesRun = tsRow !== "not run" || Boolean(tsEvent);
  const tsGrowthNm =
    numericField(tsEvent?.data, "z_avg_growth_nm") ??
    parseRegexNumber(tsRow, /Δ\s*([+-]?\d+(?:\.\d+)?)/);
  const tsAggregating =
    timeSeriesRun &&
    (booleanField(tsEvent?.data, "aggregating") === true ||
      (tsGrowthNm !== null && tsGrowthNm > 35));

  const standbyEngaged =
    booleanField(standbyEvent?.data, "standby_engaged") === true ||
    standbyRow.includes("engaged");
  const laserActive =
    !standbyEngaged &&
    (standbyRow.includes("laser active") ||
      dlsMeasured ||
      zetaMeasured ||
      dilutionRun ||
      filtrationRun ||
      timeSeriesRun);

  // Strictly visible-state fault indicators
  const turbidAlert =
    (dlsMeasured &&
      ((attenuatorPct !== null && attenuatorPct < 5.0) ||
        (g2Intercept !== null && g2Intercept < 0.75) ||
        decayProfile === "depressed-intercept-multiple-scattering")) ||
    multipleScatteringRelieved;
  const dustAlert =
    (dlsMeasured &&
      ((pdi !== null && pdi > 0.35) ||
        secondaryPeakNm !== null ||
        countRateSpikes ||
        decayProfile === "bimodal-dust-tail")) ||
    dustCleared;
  const dlvoCollapseAlert =
    zetaMeasured &&
    (dlvoStableFlag === false ||
      (zetaMv !== null && Math.abs(zetaMv) < 10.0) ||
      (condMsCm !== null && condMsCm > 5.0));
  const dlsBroadenedWarn =
    dlsMeasured &&
    !turbidAlert &&
    !dustAlert &&
    (decayProfile === "broadening-drift-decay" || (pdi !== null && pdi > 0.2));

  const stageState: BadgeState = tempOffTarget
    ? "alert"
    : tempEquilOk && cuvetteVerified
      ? "ok"
      : tempEquilOk || cuvetteVerified
        ? "warn"
        : "neutral";
  const dlsState: BadgeState = !dlsMeasured
    ? "neutral"
    : turbidAlert || dustAlert
      ? "alert"
      : dlsBroadenedWarn
        ? "warn"
        : "ok";
  const zetaState: BadgeState = !zetaMeasured
    ? "neutral"
    : dlvoCollapseAlert
      ? "alert"
      : "ok";
  const probesDone =
    (dilutionRun ? 1 : 0) + (filtrationRun ? 1 : 0) + (timeSeriesRun ? 1 : 0);
  const probeState: BadgeState =
    probesDone === 0
      ? "neutral"
      : tsAggregating || dustCleared || multipleScatteringRelieved
        ? "alert"
        : "ok";
  const standbyState: BadgeState = standbyEngaged
    ? "ok"
    : laserActive
      ? "warn"
      : "neutral";

  const badges: StatusBadge[] = [
    {
      label: tempOffTarget
        ? `Stage: ${tempC !== null ? `${tempC.toFixed(1)} °C` : "off-target"} (OFF-TARGET)`
        : tempEquilOk && cuvetteVerified
          ? `Stage: ${tempC !== null ? `${tempC.toFixed(1)} °C` : "25.0 °C"} · Cuvette OK`
          : tempEquilOk
            ? `Stage: ${tempC !== null ? `${tempC.toFixed(1)} °C` : "25.0 °C"} · Cuvette pending`
            : cuvetteVerified
              ? "Stage: ambient · Cuvette OK"
              : "Stage: ambient · Cuvette unchecked",
      state: stageState,
    },
    {
      label: !dlsMeasured
        ? "DLS 173°: not measured"
        : turbidAlert
          ? `DLS: ${zAvgNm !== null ? `${zAvgNm.toFixed(1)} nm` : "depressed"} · atten ${attenuatorPct !== null ? `${attenuatorPct.toFixed(1)}%` : "<5%"} (TURBID)`
          : dustAlert
            ? `DLS: ${zAvgNm !== null ? `${zAvgNm.toFixed(1)} nm` : "high"} · PDI ${pdi !== null ? pdi.toFixed(2) : ">0.35"} (DUST TAIL)`
            : dlsBroadenedWarn
              ? `DLS: ${zAvgNm !== null ? `${zAvgNm.toFixed(1)} nm` : "drift"} · PDI ${pdi !== null ? pdi.toFixed(2) : ">0.20"} (BROADENED)`
              : `DLS: ${zAvgNm !== null ? `${zAvgNm.toFixed(1)} nm` : "nominal"} · PDI ${pdi !== null ? pdi.toFixed(2) : "—"} · β ${g2Intercept !== null ? g2Intercept.toFixed(2) : "—"}`,
      state: dlsState,
    },
    {
      label: !zetaMeasured
        ? "Zeta / DLVO: not measured"
        : dlvoCollapseAlert
          ? `Zeta: ${zetaMv !== null ? `${zetaMv.toFixed(1)} mV` : "<10 mV"} · ${condMsCm !== null ? `${condMsCm.toFixed(1)} mS/cm` : "high salt"} (DLVO COLLAPSE)`
          : `Zeta: ${zetaMv !== null ? `${zetaMv.toFixed(1)} mV` : "stable"} · κ⁻¹ ${debyeNm !== null ? `${debyeNm.toFixed(2)} nm` : "—"}`,
      state: zetaState,
    },
    {
      label:
        probesDone === 0
          ? "Probes: dil / filt / 0–10m pending"
          : tsAggregating
            ? `Time-series: ${tsGrowthNm !== null ? `+${tsGrowthNm.toFixed(0)} nm` : "rising"} (AGGREGATION)`
            : dustCleared
              ? `0.45 µm filt: ${filteredZAvg !== null ? `${filteredZAvg.toFixed(1)} nm` : "~82 nm"} (DUST CLEARED)`
              : multipleScatteringRelieved
                ? `10× dil: ${dilutedZAvg !== null ? `${dilutedZAvg.toFixed(1)} nm` : "~82 nm"} (TURBID RECOVERED)`
                : `Probes (${probesDone}/3): single-mode stable`,
      state: probeState,
    },
    {
      label: standbyEngaged
        ? "Optical bench: shutter closed (standby)"
        : laserActive
          ? "Optical bench: 632.8 nm laser active"
          : "Optical bench: idle",
      state: standbyState,
    },
  ];

  // Autocorrelation g2(τ) - 1 polyline: x=232..434 (w=202), y=46 (1.0) to y=102 (0.0)
  const corrPts: string[] = [];
  const cx0 = 232;
  const cw = 202;
  const cyTop = 46;
  const cyBase = 102;
  const cySpan = cyBase - cyTop;
  const effBeta = g2Intercept ?? (turbidAlert ? 0.63 : 0.9);
  for (let i = 0; i <= 56; i += 1) {
    const u = i / 56;
    const x = cx0 + u * cw;
    let val = 0;
    if (dlsMeasured) {
      if (turbidAlert) {
        val = effBeta * Math.exp(-5.6 * u);
      } else if (dustAlert) {
        const fast = 0.62 * Math.exp(-4.2 * u);
        const slowTail = 0.25 * Math.exp(-0.9 * u);
        val = Math.min(0.95, fast + slowTail);
      } else if (tsAggregating || dlsBroadenedWarn) {
        val = effBeta * Math.exp(-2.2 * Math.pow(u, 0.85));
      } else {
        val = effBeta * Math.exp(-4.0 * u);
      }
    }
    const y = cyBase - val * cySpan;
    corrPts.push(`${x.toFixed(1)},${y.toFixed(1)}`);
  }

  // Size-distribution intensity sketch polyline: x=224..434 (w=210), y=122..166 (base=164)
  const sizePts: string[] = [];
  const syBase = 164;
  for (let i = 0; i <= 60; i += 1) {
    const u = i / 60;
    const x = cx0 + u * cw;
    let h = 0;
    if (dlsMeasured) {
      if (turbidAlert) {
        h = 34 * Math.exp(-0.5 * ((u - 0.26) / 0.065) ** 2);
      } else if (dustAlert) {
        const main = 22 * Math.exp(-0.5 * ((u - 0.36) / 0.065) ** 2);
        const tail = 35 * Math.exp(-0.5 * ((u - 0.84) / 0.07) ** 2);
        h = main + tail;
      } else if (tsAggregating || dlsBroadenedWarn) {
        h = 30 * Math.exp(-0.5 * ((u - 0.56) / 0.13) ** 2);
      } else {
        h = 36 * Math.exp(-0.5 * ((u - 0.36) / 0.05) ** 2);
      }
    }
    sizePts.push(`${x.toFixed(1)},${(syBase - h).toFixed(1)}`);
  }

  // Zeta bar width (0..50 mV -> 0..140 px, 25 mV line at 70 px, 10 mV line at 28 px)
  const absZeta = zetaMv !== null ? Math.abs(zetaMv) : null;
  const zetaBarW =
    absZeta !== null ? Math.max(4, Math.min(140, (absZeta / 50) * 140)) : 0;

  const svg = (
    <>
      {/* Left: 173° Backscatter Laser & Cuvette Optics */}
      <rect
        x="14"
        y="16"
        width="178"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          dlsState === "alert" ? "alert" : stageState,
        )}
        strokeWidth="1.6"
      />
      <text
        x="103"
        y="34"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        173° Backscatter Optics
      </text>

      {/* He-Ne Laser block */}
      <rect
        x="22"
        y="46"
        width="48"
        height="24"
        rx="4"
        fill={laserActive ? "var(--alert-bg)" : "var(--wash)"}
        stroke={laserActive ? "var(--legend-secondary)" : "var(--graph-border)"}
        strokeWidth="1.4"
      />
      <text
        x="46"
        y="61"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill={laserActive ? "var(--alert-ink)" : "var(--muted)"}
      >
        632.8 nm
      </text>

      {/* Attenuator gate */}
      <rect
        x="79"
        y="45"
        width="16"
        height="26"
        rx="3"
        fill={turbidAlert ? "var(--alert-bg)" : "var(--wash)"}
        stroke={turbidAlert ? "var(--legend-secondary)" : "var(--graph-border)"}
        strokeWidth="1.3"
      />
      <text
        x="87"
        y="61"
        textAnchor="middle"
        fontSize="8"
        fontWeight="700"
        fill={turbidAlert ? "var(--alert-ink)" : "var(--muted)"}
      >
        AT
      </text>

      {/* Laser beam into cuvette */}
      <line
        x1="70"
        y1="58"
        x2="112"
        y2="58"
        stroke={laserActive ? "var(--legend-secondary)" : "var(--graph-border)"}
        strokeWidth={laserActive ? "2.2" : "1.4"}
        strokeDasharray={laserActive ? undefined : "3 3"}
      />

      {/* 173° Backscatter ray to APD detector */}
      <line
        x1="126"
        y1="64"
        x2="74"
        y2="90"
        stroke={laserActive ? "var(--legend-tertiary)" : "var(--graph-border)"}
        strokeWidth="1.6"
        strokeDasharray="3 2"
      />
      <polygon
        points="78,84 71,91 81,91"
        fill={laserActive ? "var(--legend-tertiary)" : "var(--graph-border)"}
      />
      <rect
        x="22"
        y="82"
        width="50"
        height="22"
        rx="4"
        fill="var(--wash)"
        stroke="var(--graph-axis)"
        strokeWidth="1.3"
      />
      <text
        x="47"
        y="96"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        APD 173°
      </text>

      {/* Quartz / Disposable Cuvette */}
      <rect
        x="112"
        y="46"
        width="54"
        height="60"
        rx="4"
        fill={turbidAlert ? "var(--alert-bg)" : "var(--ok-bg)"}
        stroke={
          turbidAlert || dustAlert
            ? "var(--legend-secondary)"
            : cuvetteVerified
              ? "var(--pine)"
              : "var(--graph-border)"
        }
        strokeWidth="1.6"
      />
      {/* Meniscus */}
      <path
        d="M114,56 Q139,60 164,56"
        fill="none"
        stroke="var(--pine)"
        strokeWidth="1.2"
      />
      {/* Nominal nanoparticle specks */}
      <circle cx="128" cy="70" r="2" fill="var(--legend-tertiary)" />
      <circle cx="144" cy="76" r="2" fill="var(--legend-tertiary)" />
      <circle cx="134" cy="88" r="2" fill="var(--legend-tertiary)" />
      <circle cx="151" cy="92" r="2" fill="var(--legend-tertiary)" />
      {/* Visible-only fault particle overlays inside cuvette */}
      {dustAlert && !dustCleared && (
        <>
          <circle cx="126" cy="82" r="4.6" fill="var(--legend-secondary)" />
          <circle cx="152" cy="68" r="4.2" fill="var(--legend-secondary)" />
        </>
      )}
      {(tsAggregating || dlvoCollapseAlert) && (
        <>
          <circle cx="136" cy="74" r="3.4" fill="var(--warn-ink)" />
          <circle cx="141" cy="77" r="3.4" fill="var(--warn-ink)" />
          <circle cx="137" cy="81" r="3.4" fill="var(--warn-ink)" />
        </>
      )}

      {/* Peltier Thermal Stage under cuvette */}
      <rect
        x="104"
        y="108"
        width="70"
        height="19"
        rx="3"
        fill={themeFill(stageState)}
        stroke={adaptiveThemeStroke(stageState)}
        strokeWidth="1.3"
      />
      <text
        x="139"
        y="121"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(stageState)}
      >
        {tempC !== null ? `${tempC.toFixed(1)} °C` : "Ambient"}
      </text>

      {/* Optics telemetry lines */}
      <text
        x="24"
        y="144"
        fontSize="9.5"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        Cuvette: {cuvetteVerified ? "Clear · n=1.333" : "Not checked"}
      </text>
      <text
        x="24"
        y="160"
        fontSize="9.5"
        fontWeight="700"
        fill={
          turbidAlert
            ? "var(--alert-ink)"
            : dlsMeasured
              ? "var(--ok-ink)"
              : "var(--muted)"
        }
      >
        Atten:{" "}
        {attenuatorPct !== null
          ? `${attenuatorPct.toFixed(1)}%${attenuatorPct < 5 ? " (<5%!)" : ""}`
          : "—"}
      </text>
      <text x="24" y="176" fontSize="9.5" fill="var(--muted)">
        Rate:{" "}
        {countRateKcps !== null ? `${countRateKcps.toFixed(0)} kcps` : "—"}
      </text>
      <text
        x="24"
        y="192"
        fontSize="9.5"
        fontWeight="600"
        fill={themeInk(standbyState)}
      >
        Shutter:{" "}
        {standbyEngaged
          ? "Closed (standby)"
          : laserActive
            ? "Open (active)"
            : "Idle"}
      </text>

      {/* Center: Console for g2(τ) Autocorrelation & Size Distribution */}
      <rect
        x="200"
        y="16"
        width="254"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(dlsState)}
        strokeWidth="1.8"
      />
      <text
        x="327"
        y="33"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        g2(τ)−1 Decay & Size Distribution
      </text>

      {/* Top plot: g2(τ)-1 autocorrelation */}
      <rect
        x="212"
        y="40"
        width="230"
        height="68"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      <line
        x1="232"
        y1="60"
        x2="434"
        y2="60"
        stroke={turbidAlert ? "var(--legend-secondary)" : "var(--graph-grid)"}
        strokeDasharray="3 3"
      />
      <line x1="232" y1="102" x2="434" y2="102" stroke="var(--graph-axis)" />
      <text x="215" y="63" fontSize="7.5" fill="var(--muted)">
        .75
      </text>
      <text x="215" y="104" fontSize="7.5" fill="var(--muted)">
        0
      </text>
      <text x="434" y="51" textAnchor="end" fontSize="8" fill="var(--muted)">
        g2(τ)−1 vs log τ
      </text>
      {dlsMeasured ? (
        <polyline
          points={corrPts.join(" ")}
          fill="none"
          stroke={
            turbidAlert || dustAlert || tsAggregating
              ? "var(--legend-secondary)"
              : dlsBroadenedWarn
                ? "var(--warn-ink)"
                : "var(--pine)"
          }
          strokeWidth="2.1"
        />
      ) : (
        <text
          x="327"
          y="78"
          textAnchor="middle"
          fontSize="9.5"
          fill="var(--muted)"
        >
          Measure primary DLS cumulants
        </text>
      )}

      {/* Bottom plot: Size distribution sketch */}
      <rect
        x="212"
        y="114"
        width="230"
        height="58"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      <line x1="232" y1="164" x2="434" y2="164" stroke="var(--graph-axis)" />
      <text x="220" y="125" fontSize="8" fill="var(--muted)">
        Intensity %
      </text>
      <text
        x="305"
        y="125"
        textAnchor="middle"
        fontSize="8"
        fill="var(--muted)"
      >
        ~82 nm
      </text>
      <text x="432" y="125" textAnchor="end" fontSize="8" fill="var(--muted)">
        1 µm
      </text>
      <line
        x1="305"
        y1="128"
        x2="305"
        y2="164"
        stroke="var(--graph-grid)"
        strokeDasharray="2 3"
      />
      {dlsMeasured ? (
        <>
          <polyline
            points={sizePts.join(" ")}
            fill="none"
            stroke={
              turbidAlert || dustAlert || tsAggregating
                ? "var(--legend-secondary)"
                : dlsBroadenedWarn
                  ? "var(--warn-ink)"
                  : "var(--pine)"
            }
            strokeWidth="2"
          />
          {dustAlert && (
            <text
              x="362"
              y="141"
              textAnchor="middle"
              fontSize="8.5"
              fontWeight="700"
              fill="var(--alert-ink)"
            >
              {secondaryPeakNm !== null
                ? `${secondaryPeakNm.toFixed(0)} nm`
                : ">800 nm"}
            </text>
          )}
          {turbidAlert && (
            <text
              x="284"
              y="141"
              textAnchor="middle"
              fontSize="8.5"
              fontWeight="700"
              fill="var(--alert-ink)"
            >
              Depressed
            </text>
          )}
        </>
      ) : (
        <text
          x="327"
          y="147"
          textAnchor="middle"
          fontSize="9"
          fill="var(--muted)"
        >
          Size distribution awaiting scan
        </text>
      )}

      {/* Footer readout inside console */}
      <text
        x="327"
        y="189"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {dlsMeasured
          ? `Z-avg ${zAvgNm !== null ? `${zAvgNm.toFixed(1)} nm` : "—"} · PDI ${pdi !== null ? pdi.toFixed(3) : "—"} · β ${g2Intercept !== null ? g2Intercept.toFixed(2) : "—"}`
          : "Target: Z-avg ~82 nm · PDI < 0.20 · β ≥ 0.75"}
      </text>

      {/* Right: Zeta/Debye Telemetry & Orthogonal Probes */}
      <rect
        x="462"
        y="16"
        width="164"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          zetaState === "alert" || probeState === "alert" ? "alert" : zetaState,
        )}
        strokeWidth="1.6"
      />
      <text
        x="544"
        y="34"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Zeta / DLVO & Probes
      </text>

      {/* Zeta |ζ| bar gauge */}
      <text
        x="474"
        y="51"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        |ζ| Barrier
      </text>
      <text
        x="614"
        y="51"
        textAnchor="end"
        fontSize="9"
        fontWeight="700"
        fill={themeInk(zetaState)}
      >
        {zetaMv !== null ? `${zetaMv.toFixed(1)} mV` : "—"}
      </text>
      <rect
        x="474"
        y="56"
        width="140"
        height="12"
        rx="3"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {zetaBarW > 0 && (
        <rect
          x="475"
          y="57"
          width={Math.max(3, zetaBarW - 2)}
          height="10"
          rx="2"
          fill={adaptiveThemeStroke(zetaState)}
        />
      )}
      {/* 10 mV and 25 mV reference markers */}
      <line
        x1="502"
        y1="54"
        x2="502"
        y2="70"
        stroke="var(--legend-secondary)"
        strokeWidth="1.2"
        strokeDasharray="2 2"
      />
      <line
        x1="544"
        y1="54"
        x2="544"
        y2="70"
        stroke="var(--pine)"
        strokeWidth="1.3"
        strokeDasharray="2 2"
      />
      <text
        x="502"
        y="79"
        textAnchor="middle"
        fontSize="7.5"
        fill="var(--muted)"
      >
        10
      </text>
      <text
        x="544"
        y="79"
        textAnchor="middle"
        fontSize="7.5"
        fill="var(--ok-ink)"
      >
        25 mV
      </text>
      <text x="474" y="95" fontSize="9" fill="var(--muted)">
        Cond: {condMsCm !== null ? `${condMsCm.toFixed(2)} mS/cm` : "—"}
      </text>
      <text x="474" y="109" fontSize="9" fill="var(--muted)">
        Debye κ⁻¹: {debyeNm !== null ? `${debyeNm.toFixed(2)} nm` : "—"}
      </text>

      {/* 3 Orthogonal Probe indicator rows */}
      <rect
        x="472"
        y="118"
        width="144"
        height="24"
        rx="4"
        fill={themeFill(
          !dilutionRun
            ? "neutral"
            : multipleScatteringRelieved
              ? "alert"
              : "ok",
        )}
        stroke={adaptiveThemeStroke(
          !dilutionRun
            ? "neutral"
            : multipleScatteringRelieved
              ? "alert"
              : "ok",
        )}
      />
      <text
        x="544"
        y="133"
        textAnchor="middle"
        fontSize="8.8"
        fontWeight="700"
        fill={themeInk(
          !dilutionRun
            ? "neutral"
            : multipleScatteringRelieved
              ? "alert"
              : "ok",
        )}
      >
        {!dilutionRun
          ? "10× Dil: not run"
          : multipleScatteringRelieved
            ? `10× Dil: ${dilutedZAvg?.toFixed(0) ?? "82"} nm RECOVERED`
            : `10× Dil: ${dilutedZAvg?.toFixed(0) ?? "—"} nm`}
      </text>

      <rect
        x="472"
        y="146"
        width="144"
        height="24"
        rx="4"
        fill={themeFill(
          !filtrationRun ? "neutral" : dustCleared ? "alert" : "ok",
        )}
        stroke={adaptiveThemeStroke(
          !filtrationRun ? "neutral" : dustCleared ? "alert" : "ok",
        )}
      />
      <text
        x="544"
        y="161"
        textAnchor="middle"
        fontSize="8.8"
        fontWeight="700"
        fill={themeInk(
          !filtrationRun ? "neutral" : dustCleared ? "alert" : "ok",
        )}
      >
        {!filtrationRun
          ? "0.45 µm Filt: not run"
          : dustCleared
            ? `0.45 µm: DUST CLEARED`
            : `0.45 µm: ${filteredZAvg?.toFixed(0) ?? "—"} nm`}
      </text>

      <rect
        x="472"
        y="174"
        width="144"
        height="24"
        rx="4"
        fill={themeFill(
          !timeSeriesRun ? "neutral" : tsAggregating ? "alert" : "ok",
        )}
        stroke={adaptiveThemeStroke(
          !timeSeriesRun ? "neutral" : tsAggregating ? "alert" : "ok",
        )}
      />
      <text
        x="544"
        y="189"
        textAnchor="middle"
        fontSize="8.8"
        fontWeight="700"
        fill={themeInk(
          !timeSeriesRun ? "neutral" : tsAggregating ? "alert" : "ok",
        )}
      >
        {!timeSeriesRun
          ? "0–10 min: not run"
          : tsAggregating
            ? `0–10m: +${tsGrowthNm?.toFixed(0) ?? "120"} nm GROWTH`
            : `0–10m: Δ ${tsGrowthNm !== null ? `${tsGrowthNm >= 0 ? "+" : ""}${tsGrowthNm.toFixed(1)}` : "0"} nm`}
      </text>
    </>
  );

  return {
    heading: "Synthetic DLS backscatter & DLVO stability schematic",
    caption:
      "Synthetic teaching model reflecting cuvette thermal equilibration, 173° backscatter cumulants, g2(τ) decay, zeta/Debye screening, and dilution, filtration, and time-series probes.",
    badges,
    svg,
  };
}

/* 2. Sandwich ELISA 4PL Standard Curve & Prozone Triage --------------------- */

export function buildElisaAssayView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic ELISA microplate triage bench");
  const layoutVerified = bench.get("Plate layout & controls") === "verified";
  const washerChecked = bench.get("Washer prime & reader zero") === "verified";
  const readRow = bench.get("Primary OD450 − OD570 read") ?? "not read";
  const dilRow =
    bench.get("Serial dilution linearity (1:10, 1:100)") ?? "not run";
  const edgeRow = bench.get("Edge vs. center replicate audit") ?? "not run";
  const washRow = bench.get("Wash residual & substrate blank") ?? "not run";
  const spikeRow = bench.get("Spike-recovery cross-check") ?? "not run";
  const closeoutLogged = bench.get("Plate QA closeout logged") === "yes";

  const readEntry = latestActionEntry(run.log, "read_plate_od450_reference");
  const readEvent = readEntry?.events.find((e) => e.kind === "readout");
  const dilEntry = latestActionEntry(run.log, "run_serial_dilution_linearity");
  const dilEvent = dilEntry?.events.find((e) => e.kind === "readout");
  const edgeEntry = latestActionEntry(
    run.log,
    "audit_edge_vs_center_replicates",
  );
  const edgeEvent = edgeEntry?.events.find((e) => e.kind === "readout");
  const washEntry = latestActionEntry(
    run.log,
    "inspect_wash_residual_and_substrate_blank",
  );
  const washEvent = washEntry?.events.find((e) => e.kind === "readout");
  const spikeEntry = latestActionEntry(run.log, "run_spike_recovery_check");
  const spikeEvent = spikeEntry?.events.find((e) => e.kind === "readout");

  const plateRead = readRow !== "not read" || Boolean(readEvent);
  const fourPlR2 =
    numericField(readEvent?.data, "four_pl_r2") ??
    parseRegexNumber(readRow, /R²\s*=\s*(\d+(?:\.\d+)?)/);
  const fourPlR2Pass = booleanField(readEvent?.data, "four_pl_r2_pass");
  const blankOd =
    numericField(readEvent?.data, "blank_od450") ??
    numericField(washEvent?.data, "washed_assay_blank_od450") ??
    parseRegexNumber(readRow, /Blank\s*=\s*(\d+(?:\.\d+)?)/i) ??
    parseRegexNumber(washRow, /blank\s+(\d+(?:\.\d+)?)/i);
  const blankPassFlag = booleanField(readEvent?.data, "blank_pass");
  const neatOd =
    numericField(dilEvent?.data, "neat_od450") ??
    numericField(readEvent?.data, "neat_unknown_od450") ??
    parseRegexNumber(readRow, /Neat OD\s*=\s*(\d+(?:\.\d+)?)/i) ??
    parseRegexNumber(dilRow, /neat\s+(\d+(?:\.\d+)?)/i);

  const dilChecked = dilRow !== "not run" || Boolean(dilEvent);
  const dil10Od =
    numericField(dilEvent?.data, "dil_10_od450") ??
    parseRegexNumber(dilRow, /1:10\s+(\d+(?:\.\d+)?)(?!%)/);
  const dil100Od =
    numericField(dilEvent?.data, "dil_100_od450") ??
    parseRegexNumber(dilRow, /1:100\s+(\d+(?:\.\d+)?)(?!%)/);
  const rec10 =
    numericField(dilEvent?.data, "dil_10_recovery_pct") ??
    parseRegexNumber(dilRow, /1:10\s+(\d+(?:\.\d+)?)%/);
  const rec100 =
    numericField(dilEvent?.data, "dil_100_recovery_pct") ??
    parseRegexNumber(dilRow, /1:100\s+(\d+(?:\.\d+)?)%/);
  const foldJump =
    numericField(dilEvent?.data, "concentration_fold_jump") ??
    parseRegexNumber(dilRow, /~(\d+(?:\.\d+)?)×/);
  const hookFlag = booleanField(dilEvent?.data, "hook_od_jump_detected");
  const linearityPassFlag = booleanField(dilEvent?.data, "linearity_pass");

  const edgeChecked = edgeRow !== "not run" || Boolean(edgeEvent);
  const edgeDriftPct =
    numericField(edgeEvent?.data, "edge_drift_pct") ??
    parseRegexNumber(edgeRow, /(?:drift|edge)\s*([+-]?\d+(?:\.\d+)?)%/i);
  const edgeCvPct =
    numericField(edgeEvent?.data, "edge_vs_center_cv_pct") ??
    parseRegexNumber(edgeRow, /CV\s+(\d+(?:\.\d+)?)%/i);
  const uniformityPassFlag = booleanField(edgeEvent?.data, "uniformity_pass");

  const washChecked = washRow !== "not run" || Boolean(washEvent);
  const washResidualUl =
    numericField(washEvent?.data, "residual_wash_ul_per_well") ??
    parseRegexNumber(washRow, /res\s+(\d+(?:\.\d+)?)\s*µL/i);
  const neighborR =
    numericField(washEvent?.data, "neighbor_carryover_r") ??
    parseRegexNumber(washRow, /r\s*=\s*(-?\d+(?:\.\d+)?)/i);
  const subBlankOd = numericField(
    washEvent?.data,
    "substrate_only_blank_od450",
  );
  const washQcPassFlag = booleanField(washEvent?.data, "wash_qc_pass");

  const spikeChecked = spikeRow !== "not run" || Boolean(spikeEvent);
  const spikeRecPct =
    numericField(spikeEvent?.data, "spike_recovery_pct") ??
    parseRegexNumber(spikeRow, /(-?\d+(?:\.\d+)?)%/);

  // Strictly visible-state fault flags
  const r2Fail =
    plateRead &&
    (fourPlR2Pass === false ||
      (fourPlR2 !== null && fourPlR2 < 0.996) ||
      /R²=[^,]*FAIL/.test(readRow));
  const blankFail =
    plateRead &&
    (blankPassFlag === false ||
      (blankOd !== null && blankOd >= 0.06) ||
      /Blank=[^,]*FAIL/.test(readRow));
  const hookJump =
    dilChecked &&
    (hookFlag === true ||
      dilRow.includes("HOOK JUMP") ||
      (neatOd !== null && dil10Od !== null && dil10Od > neatOd + 0.25));
  const dilFloorFail =
    dilChecked &&
    !hookJump &&
    (linearityPassFlag === false || dilRow.startsWith("FAIL"));
  const edgeFail =
    edgeChecked &&
    (uniformityPassFlag === false ||
      (edgeCvPct !== null && edgeCvPct >= 5.0) ||
      edgeRow.startsWith("FAIL"));
  const washFail =
    washChecked &&
    (washQcPassFlag === false ||
      (washResidualUl !== null && washResidualUl > 3.0) ||
      washRow.startsWith("FAIL"));

  const prepState: BadgeState = closeoutLogged
    ? "ok"
    : layoutVerified && washerChecked
      ? "ok"
      : layoutVerified || washerChecked
        ? "warn"
        : "neutral";
  const curveState: BadgeState = !plateRead
    ? "neutral"
    : blankFail || r2Fail
      ? "alert"
      : "ok";
  const dilState: BadgeState = !dilChecked
    ? "neutral"
    : hookJump || dilFloorFail
      ? "alert"
      : "ok";
  const edgeState: BadgeState = !edgeChecked
    ? "neutral"
    : edgeFail
      ? "alert"
      : "ok";
  const washState: BadgeState = !washChecked
    ? blankFail
      ? "warn"
      : "neutral"
    : washFail
      ? "alert"
      : "ok";

  const badges: StatusBadge[] = [
    {
      label: closeoutLogged
        ? "Plate: QA closeout logged"
        : layoutVerified && washerChecked
          ? "Prep: layout & 450/570 zero OK"
          : layoutVerified || washerChecked
            ? "Prep: partial setup verified"
            : "Prep: layout & washer unchecked",
      state: prepState,
    },
    {
      label: !plateRead
        ? "4PL / Blank: not read"
        : blankFail
          ? `4PL: Blank ${blankOd !== null ? blankOd.toFixed(3) : ">0.06"} (HIGH BLANK)`
          : r2Fail
            ? `4PL: R² ${fourPlR2 !== null ? fourPlR2.toFixed(4) : "<0.996"} (LOW R²)`
            : `4PL: R² ${fourPlR2 !== null ? fourPlR2.toFixed(4) : "—"} · Blank ${blankOd !== null ? blankOd.toFixed(3) : "—"}`,
      state: curveState,
    },
    {
      label: !dilChecked
        ? "Dilutions 1:10/1:100: not run"
        : hookJump
          ? `Dilutions: HOOK JUMP (~${foldJump !== null ? foldJump.toFixed(0) : "100"}×)`
          : dilFloorFail
            ? `Dilutions: 1:100 floor bias (${rec100 !== null ? `${rec100.toFixed(0)}%` : "FAIL"})`
            : `Dilutions: 1:10 ${rec10 !== null ? `${rec10.toFixed(0)}%` : "OK"} · 1:100 ${rec100 !== null ? `${rec100.toFixed(0)}%` : "OK"}`,
      state: dilState,
    },
    {
      label: !edgeChecked
        ? "Edge audit: not run"
        : edgeFail
          ? `Edge audit: ${edgeDriftPct !== null ? `${edgeDriftPct >= 0 ? "+" : ""}${edgeDriftPct.toFixed(1)}%` : "+28%"} · CV ${edgeCvPct !== null ? `${edgeCvPct.toFixed(1)}%` : ">5%"} (DRIFT)`
          : `Edge audit: CV ${edgeCvPct !== null ? `${edgeCvPct.toFixed(1)}%` : "<5%"} (uniform)`,
      state: edgeState,
    },
    {
      label: !washChecked
        ? blankFail
          ? "Wash / Blank: inspect wash (high blank)"
          : "Wash / Blank: not inspected"
        : washFail
          ? `Wash: ${washResidualUl !== null ? `${washResidualUl.toFixed(1)} µL` : "high"} · r=${neighborR !== null ? neighborR.toFixed(2) : ">0.8"} (CARRYOVER)`
          : `Wash: ${washResidualUl !== null ? `${washResidualUl.toFixed(1)} µL` : "≤3 µL"} · r=${neighborR !== null ? neighborR.toFixed(2) : "0.0"} (clean)`,
      state: washState,
    },
  ];

  // 4PL curve coordinates inside x=238..422 (w=184), y=48 (OD=3.0) to y=148 (OD=0.0)
  const plotX0 = 238;
  const plotW = 184;
  const plotYTop = 48;
  const plotYBase = 148;
  const odToY = (od: number) =>
    plotYBase - Math.max(0, Math.min(3.0, od)) * ((plotYBase - plotYTop) / 3.0);

  const fourPlPts: string[] = [];
  const baseFloor = blankFail ? (blankOd ?? 0.34) : 0.04;
  for (let i = 0; i <= 40; i += 1) {
    const u = i / 40;
    const x = plotX0 + u * (plotW * 0.78);
    // Log-concentration sweep from ~5 pg/mL to ~2500 pg/mL
    const conc = 5 * Math.pow(500, u);
    const od =
      baseFloor + (2.95 - baseFloor) / (1 + Math.pow(290 / conc, 1.12));
    fourPlPts.push(`${x.toFixed(1)},${odToY(od).toFixed(1)}`);
  }

  // Descending high-dose arm drawn ONLY when hookJump is visibly revealed
  const hookArmPts: string[] = [];
  if (hookJump) {
    for (let i = 0; i <= 16; i += 1) {
      const u = i / 16;
      const x = plotX0 + plotW * (0.78 + 0.2 * u);
      const conc = 2500 * Math.pow(4.2, u);
      const denom = 1 + Math.pow(290 / conc, 1.12) + Math.pow(conc / 5050, 5.0);
      const od = 0.04 + (2.95 - 0.04) / denom;
      hookArmPts.push(`${x.toFixed(1)},${odToY(od).toFixed(1)}`);
    }
  }

  // 96-well microplate grid cells (8 rows A-H x 12 cols 1-12)
  const wellCircles: {
    key: string;
    cx: number;
    cy: number;
    fill: string;
    fillOpacity?: number;
    stroke: string;
    sw: number;
  }[] = [];
  for (let r = 0; r < 8; r += 1) {
    for (let c = 0; c < 12; c += 1) {
      const cx = 34 + c * 13.2;
      const cy = 55 + r * 12.0;
      const isPerimeter = r === 0 || r === 7 || c === 0 || c === 11;
      const isEdgeQc = (r === 0 || r === 7) && (c === 2 || c === 9);
      const isCenterQc = r >= 2 && r <= 5 && c === 4;
      const isStdCol = c === 0 || c === 1;
      const isBlankWell = (r === 0 || r === 1) && c === 3;

      let fill = "var(--wash)";
      let fillOpacity: number | undefined;
      let stroke = "var(--graph-border)";
      let sw = 0.8;

      if (plateRead) {
        if (isStdCol) {
          fill = "var(--pine)";
          fillOpacity = Number((0.12 + r * 0.12).toFixed(2));
          stroke = "var(--pine)";
        } else if (isBlankWell) {
          fill = washFail || blankFail ? "var(--alert-bg)" : "var(--paper)";
          stroke =
            washFail || blankFail ? "var(--legend-secondary)" : "var(--pine)";
          sw = washFail || blankFail ? 1.3 : 0.9;
        } else if (c >= 6 && c <= 8 && r >= 2 && r <= 5) {
          fill = hookJump ? "var(--alert-bg)" : "var(--avail-bg)";
          stroke = hookJump
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)";
        }
      }

      if (edgeChecked) {
        if (isEdgeQc) {
          fill = edgeFail ? "var(--alert-bg)" : "var(--ok-bg)";
          fillOpacity = undefined;
          stroke = edgeFail ? "var(--legend-secondary)" : "var(--pine)";
          sw = 1.5;
        } else if (isCenterQc) {
          fill = "var(--ok-bg)";
          fillOpacity = undefined;
          stroke = "var(--pine)";
          sw = 1.4;
        } else if (edgeFail && isPerimeter) {
          stroke = "var(--legend-secondary)";
          sw = 1.1;
        }
      }

      wellCircles.push({
        key: `w-${r}-${c}`,
        cx,
        cy,
        fill,
        fillOpacity,
        stroke,
        sw,
      });
    }
  }

  // Dilution bar heights (0..3.0 OD -> 0..48 px)
  const barMaxH = 48;
  const odBarH = (od: number | null) =>
    od !== null ? Math.max(3, Math.min(barMaxH, (od / 3.0) * barMaxH)) : 0;
  const effNeatOd = neatOd ?? (dilChecked ? (hookJump ? 0.42 : 2.12) : null);
  const effDil10Od = dil10Od ?? (dilChecked ? (hookJump ? 2.08 : 0.85) : null);
  const effDil100Od =
    dil100Od ?? (dilChecked ? (hookJump ? 0.72 : 0.14) : null);

  // Wash residual gauge width (0..25 uL -> 0..148 px, 3 uL tick at 18 px)
  const washBarW =
    washResidualUl !== null
      ? Math.max(4, Math.min(148, (washResidualUl / 25) * 148))
      : washFail
        ? 110
        : 0;

  const svg = (
    <>
      {/* Left: 96-Well Microplate Heatmap */}
      <rect
        x="14"
        y="16"
        width="186"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(edgeFail || washFail ? "alert" : prepState)}
        strokeWidth="1.6"
      />
      <text
        x="107"
        y="33"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        96-Well Plate Heatmap
      </text>
      <rect
        x="25"
        y="45"
        width="166"
        height="104"
        rx="5"
        fill="var(--graph-bg)"
        stroke={edgeFail ? "var(--legend-secondary)" : "var(--graph-border)"}
        strokeWidth={edgeFail ? "1.8" : "1.2"}
      />
      <text
        x="34"
        y="42"
        textAnchor="middle"
        fontSize="7.5"
        fill="var(--muted)"
      >
        1
      </text>
      <text
        x="100"
        y="42"
        textAnchor="middle"
        fontSize="7.5"
        fill="var(--muted)"
      >
        6
      </text>
      <text
        x="179"
        y="42"
        textAnchor="middle"
        fontSize="7.5"
        fill="var(--muted)"
      >
        12
      </text>
      <text
        x="20"
        y="58"
        textAnchor="middle"
        fontSize="7.5"
        fill="var(--muted)"
      >
        A
      </text>
      <text
        x="20"
        y="142"
        textAnchor="middle"
        fontSize="7.5"
        fill="var(--muted)"
      >
        H
      </text>
      {wellCircles.map((w) => (
        <circle
          key={w.key}
          cx={w.cx}
          cy={w.cy}
          r="4.2"
          fill={w.fill}
          fillOpacity={w.fillOpacity}
          stroke={w.stroke}
          strokeWidth={w.sw}
        />
      ))}
      <text
        x="107"
        y="168"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(edgeState)}
      >
        {!edgeChecked
          ? layoutVerified
            ? "Layout verified · Edge unchecked"
            : "Plate map awaiting verification"
          : edgeFail
            ? `Edge ${edgeDriftPct !== null ? `${edgeDriftPct >= 0 ? "+" : ""}${edgeDriftPct.toFixed(1)}%` : "+28%"} (CV ${edgeCvPct?.toFixed(1) ?? ">5"}%)`
            : `Uniform plate (CV ${edgeCvPct?.toFixed(1) ?? "<5"}%)`}
      </text>
      <text
        x="107"
        y="185"
        textAnchor="middle"
        fontSize="8.8"
        fill="var(--muted)"
      >
        {spikeChecked && spikeRecPct !== null
          ? `Spike rec: ${spikeRecPct.toFixed(1)}%`
          : closeoutLogged
            ? "QA closeout archived"
            : "Cols 1–2: Std · Edge vs Center QC"}
      </text>

      {/* Center: 4PL Calibration Curve */}
      <rect
        x="208"
        y="16"
        width="230"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          hookJump || blankFail
            ? "alert"
            : r2Fail
              ? "warn"
              : plateRead
                ? "ok"
                : "neutral",
        )}
        strokeWidth="1.8"
      />
      <text
        x="323"
        y="34"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        4PL Calibration Curve (OD450)
      </text>
      <rect
        x="234"
        y="42"
        width="192"
        height="112"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      <line x1="238" y1="148" x2="422" y2="148" stroke="var(--graph-axis)" />
      <line
        x1="238"
        y1="98"
        x2="422"
        y2="98"
        stroke="var(--graph-grid)"
        strokeDasharray="3 3"
      />
      <text x="230" y="52" textAnchor="end" fontSize="7.5" fill="var(--muted)">
        3.0
      </text>
      <text x="230" y="101" textAnchor="end" fontSize="7.5" fill="var(--muted)">
        1.5
      </text>
      <text x="230" y="150" textAnchor="end" fontSize="7.5" fill="var(--muted)">
        0.0
      </text>
      {plateRead ? (
        <>
          {blankFail && (
            <line
              x1="238"
              y1={odToY(blankOd ?? 0.34)}
              x2="422"
              y2={odToY(blankOd ?? 0.34)}
              stroke="var(--legend-secondary)"
              strokeWidth="1.4"
              strokeDasharray="4 2"
            />
          )}
          <polyline
            points={fourPlPts.join(" ")}
            fill="none"
            stroke={r2Fail || blankFail ? "var(--warn-ink)" : "var(--pine)"}
            strokeWidth="2.2"
          />
          {hookJump && (
            <>
              <polyline
                points={hookArmPts.join(" ")}
                fill="none"
                stroke="var(--legend-secondary)"
                strokeWidth="2.2"
                strokeDasharray="4 2"
              />
              <circle
                cx="412"
                cy={odToY(effNeatOd ?? 0.42)}
                r="3.8"
                fill="var(--legend-secondary)"
              />
              <text
                x="398"
                y="70"
                textAnchor="middle"
                fontSize="8.5"
                fontWeight="700"
                fill="var(--alert-ink)"
              >
                HOOK ARM
              </text>
            </>
          )}
          {!hookJump && effNeatOd !== null && (
            <circle
              cx="352"
              cy={odToY(effNeatOd)}
              r="3.6"
              fill="var(--legend-tertiary)"
              stroke="var(--graph-bg)"
              strokeWidth="0.9"
            />
          )}
        </>
      ) : (
        <>
          <polyline
            points={fourPlPts.join(" ")}
            fill="none"
            stroke="var(--graph-border)"
            strokeWidth="1.4"
            strokeDasharray="4 4"
          />
          <text
            x="330"
            y="102"
            textAnchor="middle"
            fontSize="9.5"
            fill="var(--muted)"
          >
            Read OD450 to plot 4PL fit
          </text>
        </>
      )}
      <text
        x="323"
        y="174"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {plateRead
          ? `R² ${fourPlR2 !== null ? fourPlR2.toFixed(4) : "—"} · Blank ${blankOd !== null ? blankOd.toFixed(3) : "—"}`
          : "Gate: R² ≥ 0.996 · Blank < 0.060"}
      </text>
      <text
        x="323"
        y="191"
        textAnchor="middle"
        fontSize="9"
        fill="var(--muted)"
      >
        {plateRead && effNeatOd !== null
          ? `Neat OD450 = ${effNeatOd.toFixed(3)} · 8-pt (0–2000 pg/mL)`
          : "Dual-wavelength 450 − 570 nm"}
      </text>

      {/* Right Top: Neat vs 1:10 / 1:100 Dilution Bars */}
      <rect
        x="446"
        y="16"
        width="180"
        height="108"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(dilState)}
        strokeWidth="1.6"
      />
      <text
        x="536"
        y="33"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Serial Dilution OD450
      </text>
      <line x1="462" y1="92" x2="610" y2="92" stroke="var(--graph-axis)" />
      {[
        { label: "Neat", x: 474, od: effNeatOd, alert: hookJump },
        { label: "1:10", x: 522, od: effDil10Od, alert: hookJump },
        { label: "1:100", x: 570, od: effDil100Od, alert: dilFloorFail },
      ].map((bar) => {
        const bh = dilChecked ? odBarH(bar.od) : 0;
        return (
          <g key={bar.label}>
            <rect
              x={bar.x}
              y={44}
              width="28"
              height={barMaxH}
              rx="3"
              fill="var(--wash)"
              stroke="var(--graph-border)"
            />
            {bh > 0 && (
              <rect
                x={bar.x + 1}
                y={92 - bh}
                width="26"
                height={bh}
                rx="2"
                fill={bar.alert ? "var(--legend-secondary)" : "var(--pine)"}
              />
            )}
            <text
              x={bar.x + 14}
              y="104"
              textAnchor="middle"
              fontSize="8.5"
              fontWeight="600"
              fill="var(--muted)"
            >
              {bar.label}
            </text>
          </g>
        );
      })}
      {hookJump && (
        <text
          x="536"
          y="117"
          textAnchor="middle"
          fontSize="8.8"
          fontWeight="700"
          fill="var(--alert-ink)"
        >
          HOOK JUMP ↑ (~{foldJump?.toFixed(0) ?? "100"}×)
        </text>
      )}
      {!hookJump && (
        <text
          x="536"
          y="117"
          textAnchor="middle"
          fontSize="8.5"
          fontWeight={dilFloorFail ? "700" : "600"}
          fill={themeInk(dilState)}
        >
          {!dilChecked
            ? "Run 1:10 & 1:100 check"
            : dilFloorFail
              ? "1:100 floor collision"
              : `1:10 ${rec10?.toFixed(0) ?? "100"}% · 1:100 ${rec100?.toFixed(0) ?? "100"}%`}
        </text>
      )}

      {/* Right Bottom: Wash Residual & Blank Carryover Gauge */}
      <rect
        x="446"
        y="130"
        width="180"
        height="74"
        rx="8"
        fill={themeFill(washState)}
        stroke={adaptiveThemeStroke(washState)}
        strokeWidth="1.6"
      />
      <text
        x="536"
        y="146"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Wash Residual & Blank
      </text>
      <rect
        x="462"
        y="153"
        width="148"
        height="12"
        rx="3"
        fill="var(--paper)"
        stroke="var(--graph-border)"
      />
      {washBarW > 0 && (
        <rect
          x="463"
          y="154"
          width={Math.max(3, washBarW - 2)}
          height="10"
          rx="2"
          fill={washFail ? "var(--legend-secondary)" : "var(--pine)"}
        />
      )}
      <line
        x1="480"
        y1="151"
        x2="480"
        y2="167"
        stroke="var(--graph-axis)"
        strokeWidth="1.4"
        strokeDasharray="2 2"
      />
      <text
        x="536"
        y="181"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill={themeInk(washState)}
      >
        {!washChecked
          ? blankFail
            ? `Blank ${blankOd?.toFixed(3) ?? "≥0.06"} HIGH · inspect`
            : "Limit ≤ 3.0 µL · Blank < 0.06"
          : washFail
            ? `${washResidualUl !== null ? `${washResidualUl.toFixed(1)} µL` : "High"} · r=${neighborR !== null ? neighborR.toFixed(2) : "—"}`
            : `${washResidualUl !== null ? `${washResidualUl.toFixed(1)} µL` : "≤3 µL"} · Sub ${subBlankOd !== null ? subBlankOd.toFixed(3) : "clean"}`}
      </text>
      <text
        x="536"
        y="195"
        textAnchor="middle"
        fontSize="8.5"
        fill="var(--muted)"
      >
        {washChecked
          ? washFail
            ? "Neighbor conjugate bleed"
            : "Clean manifold aspiration"
          : "Inspect wash & TMB blank"}
      </text>
    </>
  );

  return {
    heading: "Synthetic sandwich ELISA 96-well plate & 4PL curve schematic",
    caption:
      "Synthetic teaching model mirroring 96-well plate layout, 4PL calibration fit, edge-vs-center uniformity, serial dilution linearity, and wash-blank QA readouts.",
    badges,
    svg,
  };
}

/* 3. Concrete Cylinder Compression & Structural Rebar QA Triage ------------- */

export function buildConcreteRebarView(run: BenchRun): SchematicView {
  const bench = panelMap(
    run,
    "Synthetic concrete compression & rebar QA bench",
  );
  const curingRow =
    bench.get("Curing log & cylinder geometry") ?? "not checked";
  const planarityRow =
    bench.get("End planarity & elastomeric caps") ?? "not inspected";
  const shieldRow =
    bench.get("Compression safety shield") ?? "open (press interlocked)";
  const pressRow = bench.get("Hydraulic press status") ?? "standby (0.0 kN)";
  const batchRow =
    bench.get("Fresh slump & w/c batch ticket") ?? "not reviewed";
  const cyl1Row = bench.get("Cylinder #1 compression test") ?? "not run";
  const compRow = bench.get("Leveled companion Cylinder #2") ?? "not run";
  const coverRow = bench.get("Mock slab cover-meter scan") ?? "not run";
  const upvRow = bench.get("Mock slab UPV consolidation scan") ?? "not run";

  const planEntry = latestActionEntry(
    run.log,
    "inspect_end_planarity_and_caps",
  );
  const planEvent = planEntry?.events.find((e) => e.kind === "readout");
  const batchEntry = latestActionEntry(
    run.log,
    "review_fresh_slump_and_wc_batch",
  );
  const batchEvent = batchEntry?.events.find((e) => e.kind === "readout");
  const cyl1Entry = latestActionEntry(run.log, "run_cylinder_compression_test");
  const cyl1Event = cyl1Entry?.events.find((e) => e.kind === "readout");
  const compEntry = latestActionEntry(
    run.log,
    "retest_leveled_companion_cylinder",
  );
  const compEvent = compEntry?.events.find((e) => e.kind === "readout");
  const coverEntry = latestActionEntry(run.log, "scan_rebar_cover_meter");
  const coverEvent = coverEntry?.events.find((e) => e.kind === "readout");
  const upvEntry = latestActionEntry(run.log, "run_ultrasonic_pulse_velocity");
  const upvEvent = upvEntry?.events.find((e) => e.kind === "readout");

  const curingVerified = curingRow.startsWith("verified");
  const planarityChecked =
    planarityRow !== "not inspected" || Boolean(planEvent);
  const endTiltDeg =
    numericField(planEvent?.data, "end_tilt_deg") ??
    (planarityChecked ? parseFirstNumber(planarityRow) : null);
  const planarityOkFlag = booleanField(planEvent?.data, "planarity_ok");
  const planarityOffSpec =
    planarityChecked &&
    (planarityOkFlag === false ||
      (endTiltDeg !== null && endTiltDeg > 0.5) ||
      planarityRow.includes("OFF-SPEC"));

  const shieldEngaged = shieldRow.startsWith("engaged");
  const pressHold = pressRow.includes("post-break hold");
  const pressDepressurized = pressRow.includes("depressurized");

  const batchReviewed = batchRow !== "not reviewed" || Boolean(batchEvent);
  const slumpMm =
    numericField(batchEvent?.data, "slump_mm") ??
    parseRegexNumber(batchRow, /slump\s+(\d+(?:\.\d+)?)/i);
  const wcRatio =
    numericField(batchEvent?.data, "water_cement_ratio") ??
    parseRegexNumber(batchRow, /w\/c\s+(\d+(?:\.\d+)?)/i);
  const batchNominalFlag = booleanField(batchEvent?.data, "batch_nominal");
  const batchHighWc =
    batchReviewed &&
    (batchNominalFlag === false ||
      (wcRatio !== null && wcRatio > 0.48) ||
      batchRow.includes("HIGH SLUMP"));

  const cyl1Tested = cyl1Row !== "not run" || Boolean(cyl1Event);
  const cyl1Fc =
    numericField(cyl1Event?.data, "fc_mpa") ??
    (cyl1Tested ? parseFirstNumber(cyl1Row) : null);
  const cyl1MeetsFlag = booleanField(cyl1Event?.data, "meets_target_fc");
  const cyl1FractureType = stringField(cyl1Event?.data, "fracture_type") ?? "";
  const cyl1RateInBand = booleanField(cyl1Event?.data, "rate_in_band");
  const cyl1Eccentric =
    cyl1Tested &&
    (cyl1FractureType === "type-4-5-eccentric-shear" ||
      cyl1Row.includes("Type 4/5") ||
      cyl1Row.includes("eccentric"));
  const cyl1BelowTarget =
    cyl1Tested && (cyl1MeetsFlag === false || (cyl1Fc !== null && cyl1Fc < 35));
  const rateOutOfBand = cyl1Tested && cyl1RateInBand === false;

  const compTested = compRow !== "not run" || Boolean(compEvent);
  const compFc =
    numericField(compEvent?.data, "fc_mpa") ??
    (compTested ? parseFirstNumber(compRow) : null);
  const compMeetsFlag = booleanField(compEvent?.data, "meets_target_fc");
  const reboundQ =
    numericField(compEvent?.data, "rebound_index_q") ??
    parseRegexNumber(compRow, /Q\s*=\s*(\d+)/);
  const compBelowTarget =
    compTested && (compMeetsFlag === false || (compFc !== null && compFc < 35));

  const coverScanned = coverRow !== "not run" || Boolean(coverEvent);
  const minCoverMm =
    numericField(coverEvent?.data, "min_cover_mm") ??
    (coverScanned ? parseFirstNumber(coverRow) : null);
  const coverOkFlag = booleanField(coverEvent?.data, "cover_ok");
  const coverShallow =
    coverScanned &&
    (coverOkFlag === false ||
      (minCoverMm !== null && minCoverMm < 40.0) ||
      coverRow.includes("SHALLOW"));

  const upvRun = upvRow !== "not run" || Boolean(upvEvent);
  const upvKmS =
    numericField(upvEvent?.data, "upv_km_s") ??
    (upvRun ? parseFirstNumber(upvRow) : null);
  const qualityBand = stringField(upvEvent?.data, "quality_band") ?? "";
  const honeycombFlag = booleanField(upvEvent?.data, "honeycomb_detected");
  const upvHoneycomb =
    upvRun &&
    (honeycombFlag === true ||
      qualityBand === "poor-honeycomb-void" ||
      (upvKmS !== null && upvKmS < 3.5) ||
      upvRow.includes("honeycomb void pocket"));
  const upvModerate =
    upvRun &&
    !upvHoneycomb &&
    (qualityBand === "moderate-porous-paste" ||
      (upvKmS !== null && upvKmS < 4.1));

  const shieldPlanState: BadgeState = planarityOffSpec
    ? "alert"
    : shieldEngaged || planarityChecked
      ? "ok"
      : "neutral";
  const cyl1State: BadgeState = !cyl1Tested
    ? "neutral"
    : cyl1Eccentric || cyl1BelowTarget
      ? "alert"
      : rateOutOfBand
        ? "warn"
        : "ok";
  const batchCompState: BadgeState = compTested
    ? compBelowTarget
      ? "alert"
      : "ok"
    : batchReviewed
      ? batchHighWc
        ? "alert"
        : "ok"
      : "neutral";
  const coverState: BadgeState = !coverScanned
    ? "neutral"
    : coverShallow
      ? "alert"
      : "ok";
  const upvState: BadgeState = !upvRun
    ? "neutral"
    : upvHoneycomb
      ? "alert"
      : upvModerate
        ? "warn"
        : "ok";

  const badges: StatusBadge[] = [
    {
      label: planarityOffSpec
        ? `Planarity: ${endTiltDeg !== null ? `${endTiltDeg.toFixed(2)}°` : ">0.5°"} OFF-SPEC · Shield ${shieldEngaged ? "closed" : "open"}`
        : shieldEngaged
          ? `Shield: closed${planarityChecked && endTiltDeg !== null ? ` · Tilt ${endTiltDeg.toFixed(2)}°` : ""}`
          : planarityChecked
            ? `Planarity: ${endTiltDeg !== null ? `${endTiltDeg.toFixed(2)}°` : "OK"} · Shield open`
            : "Shield: open · Planarity unchecked",
      state: shieldPlanState,
    },
    {
      label: !cyl1Tested
        ? "Cyl #1: not tested"
        : cyl1Eccentric
          ? `Cyl #1: ${cyl1Fc !== null ? `${cyl1Fc.toFixed(1)} MPa` : "low"} (Type 4/5 SHEAR)`
          : cyl1BelowTarget
            ? `Cyl #1: ${cyl1Fc !== null ? `${cyl1Fc.toFixed(1)} MPa` : "<35 MPa"} (LOW f'c)`
            : rateOutOfBand
              ? `Cyl #1: ${cyl1Fc !== null ? `${cyl1Fc.toFixed(1)} MPa` : "tested"} (RATE BIAS)`
              : `Cyl #1: ${cyl1Fc !== null ? `${cyl1Fc.toFixed(1)} MPa` : "≥35 MPa"} (Type 1/2)`,
      state: cyl1State,
    },
    {
      label: compTested
        ? compBelowTarget
          ? `Comp #2: ${compFc !== null ? `${compFc.toFixed(1)} MPa` : "<35 MPa"} (LOW MIX)`
          : cyl1BelowTarget
            ? `Comp #2: ${compFc !== null ? `${compFc.toFixed(1)} MPa` : "≥35 MPa"} (RECOVERED)`
            : `Comp #2: ${compFc !== null ? `${compFc.toFixed(1)} MPa` : "OK"}${reboundQ !== null ? ` · Q=${reboundQ}` : ""}`
        : batchReviewed
          ? batchHighWc
            ? `Batch: w/c ${wcRatio !== null ? wcRatio.toFixed(2) : ">0.48"} · Slump ${slumpMm ?? "—"} mm (HIGH w/c)`
            : `Batch: w/c ${wcRatio !== null ? wcRatio.toFixed(2) : "0.45"} · Slump ${slumpMm ?? "—"} mm`
          : "Batch / Comp #2: pending",
      state: batchCompState,
    },
    {
      label: !coverScanned
        ? "Slab cover: not scanned"
        : coverShallow
          ? `Cover: ${minCoverMm !== null ? `${minCoverMm.toFixed(1)} mm` : "<40 mm"} (SHALLOW)`
          : `Cover: ${minCoverMm !== null ? `${minCoverMm.toFixed(1)} mm` : "≥40 mm"} (OK)`,
      state: coverState,
    },
    {
      label: !upvRun
        ? "Slab UPV: not run"
        : upvHoneycomb
          ? `UPV: ${upvKmS !== null ? `${upvKmS.toFixed(2)} km/s` : "<3.5"} (HONEYCOMB)`
          : upvModerate
            ? `UPV: ${upvKmS !== null ? `${upvKmS.toFixed(2)} km/s` : "moderate"} (porous)`
            : `UPV: ${upvKmS !== null ? `${upvKmS.toFixed(2)} km/s` : "≥4.1"} (dense)`,
      state: upvState,
    },
  ];

  // Rebar vertical placement inside mock slab (top surface y=56, 40 mm spec line y=76)
  const rebarY = coverShallow ? 64 : 86;

  const svg = (
    <>
      {/* Left: Hydraulic Compression Frame & Cylinder Specimen */}
      <rect
        x="14"
        y="16"
        width="258"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          cyl1State === "alert" || planarityOffSpec ? "alert" : shieldPlanState,
        )}
        strokeWidth="1.6"
      />
      <text
        x="143"
        y="34"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Hydraulic Compression Frame
      </text>

      {/* Press structural tie columns & crosshead */}
      <rect
        x="30"
        y="44"
        width="128"
        height="10"
        rx="2"
        fill="var(--graph-axis)"
      />
      <rect x="34" y="54" width="8" height="114" fill="var(--graph-border)" />
      <rect x="146" y="54" width="8" height="114" fill="var(--graph-border)" />
      <rect
        x="30"
        y="164"
        width="128"
        height="12"
        rx="2"
        fill="var(--graph-axis)"
      />

      {/* Hydraulic ram & upper bearing platen */}
      <rect x="84" y="54" width="20" height="12" fill="var(--graph-border)" />
      <rect
        x="64"
        y="66"
        width="60"
        height="6"
        rx="1"
        fill="var(--graph-axis)"
      />

      {/* Top elastomeric cap (visibly skewed ONLY if planarityOffSpec) */}
      {planarityOffSpec ? (
        <polygon
          points="68,72 120,76 120,81 68,77"
          fill="var(--alert-bg)"
          stroke="var(--legend-secondary)"
          strokeWidth="1.4"
        />
      ) : (
        <rect
          x="68"
          y="72"
          width="52"
          height="5"
          fill="var(--wash)"
          stroke="var(--graph-axis)"
          strokeWidth="1"
        />
      )}

      {/* Concrete cylinder specimen (150 x 300 mm) */}
      <rect
        x="68"
        y="77"
        width="52"
        height="82"
        rx="2"
        fill={
          cyl1Eccentric || cyl1BelowTarget
            ? "var(--alert-bg)"
            : cyl1Tested
              ? "var(--ok-bg)"
              : "var(--wash)"
        }
        stroke={
          cyl1Eccentric || cyl1BelowTarget
            ? "var(--legend-secondary)"
            : cyl1Tested
              ? "var(--pine)"
              : "var(--graph-axis)"
        }
        strokeWidth="1.6"
      />
      {/* Bottom cap */}
      <rect
        x="68"
        y="159"
        width="52"
        height="5"
        fill="var(--wash)"
        stroke="var(--graph-axis)"
        strokeWidth="1"
      />

      {/* Fracture pattern overlay ONLY after Cylinder #1 compression test */}
      {cyl1Tested &&
        (cyl1Eccentric ? (
          <>
            <polyline
              points="72,78 96,112 118,150"
              fill="none"
              stroke="var(--legend-secondary)"
              strokeWidth="2.1"
            />
            <polyline
              points="78,79 86,104 74,132"
              fill="none"
              stroke="var(--legend-secondary)"
              strokeWidth="1.5"
              strokeDasharray="3 2"
            />
            <rect
              x="73"
              y="138"
              width="42"
              height="13"
              rx="2"
              fill="var(--paper)"
              fillOpacity="0.92"
            />
            <text
              x="94"
              y="148"
              textAnchor="middle"
              fontSize="8"
              fontWeight="700"
              fill="var(--alert-ink)"
            >
              Type 4/5
            </text>
          </>
        ) : (
          <>
            <polyline
              points="70,79 94,116 118,79"
              fill="none"
              stroke={
                cyl1BelowTarget ? "var(--legend-secondary)" : "var(--pine)"
              }
              strokeWidth="1.8"
            />
            <polyline
              points="70,157 94,120 118,157"
              fill="none"
              stroke={
                cyl1BelowTarget ? "var(--legend-secondary)" : "var(--pine)"
              }
              strokeWidth="1.8"
            />
            <rect
              x="73"
              y="112"
              width="42"
              height="13"
              rx="2"
              fill="var(--paper)"
              fillOpacity="0.92"
            />
            <text
              x="94"
              y="122"
              textAnchor="middle"
              fontSize="8"
              fontWeight="700"
              fill={cyl1BelowTarget ? "var(--alert-ink)" : "var(--ok-ink)"}
            >
              Type 1/2
            </text>
          </>
        ))}

      {/* Polycarbonate safety shield door overlay */}
      <rect
        x="45"
        y="58"
        width="98"
        height="104"
        rx="4"
        fill={shieldEngaged ? "var(--ok-bg)" : "none"}
        fillOpacity={shieldEngaged ? "0.26" : "0"}
        stroke={shieldEngaged ? "var(--pine)" : "var(--graph-border)"}
        strokeWidth={shieldEngaged ? "1.6" : "1.2"}
        strokeDasharray={shieldEngaged ? undefined : "4 3"}
      />
      <text
        x="94"
        y="191"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill={shieldEngaged ? "var(--ok-ink)" : "var(--muted)"}
      >
        {shieldEngaged ? "Safety shield: CLOSED" : "Safety shield: open"}
      </text>

      {/* Press & Cylinder telemetry column */}
      <text
        x="166"
        y="58"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Curing/Dims
      </text>
      <text
        x="166"
        y="71"
        fontSize="8.8"
        fill={curingVerified ? "var(--ok-ink)" : "var(--muted)"}
      >
        {curingVerified ? "28d · 150×300" : "Not checked"}
      </text>

      <text
        x="166"
        y="90"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Cyl #1 f&apos;c
      </text>
      <text
        x="166"
        y="103"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(cyl1State)}
      >
        {cyl1Fc !== null ? `${cyl1Fc.toFixed(1)} MPa` : "Not run"}
      </text>

      <text
        x="166"
        y="122"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Comp #2
      </text>
      <text
        x="166"
        y="135"
        fontSize="9.5"
        fontWeight="700"
        fill={
          !compTested
            ? "var(--muted)"
            : compBelowTarget
              ? "var(--alert-ink)"
              : "var(--ok-ink)"
        }
      >
        {compFc !== null ? `${compFc.toFixed(1)} MPa` : "Not run"}
      </text>

      <text
        x="166"
        y="154"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Batch w/c
      </text>
      <text
        x="166"
        y="167"
        fontSize="9"
        fontWeight="700"
        fill={
          batchHighWc
            ? "var(--alert-ink)"
            : batchReviewed
              ? "var(--ok-ink)"
              : "var(--muted)"
        }
      >
        {batchReviewed
          ? `${wcRatio !== null ? wcRatio.toFixed(2) : "—"} · ${slumpMm ?? "—"}mm`
          : "Not reviewed"}
      </text>

      <text
        x="166"
        y="191"
        fontSize="8.8"
        fontWeight="700"
        fill={
          pressHold
            ? "var(--warn-ink)"
            : pressDepressurized
              ? "var(--ok-ink)"
              : "var(--muted)"
        }
      >
        {pressHold
          ? "Press: HOLD!"
          : pressDepressurized
            ? "Press: 0 kN OK"
            : "Press: standby"}
      </text>

      {/* Right: Mock Structural Slab Cross-Section (Rebar Cover & UPV) */}
      <rect
        x="282"
        y="16"
        width="344"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          coverShallow || upvHoneycomb
            ? "alert"
            : upvModerate
              ? "warn"
              : coverScanned || upvRun
                ? "ok"
                : "neutral",
        )}
        strokeWidth="1.6"
      />
      <text
        x="454"
        y="34"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Mock Slab Cross-Section · Cover & UPV (250 mm)
      </text>

      {/* Concrete slab cross-section block */}
      <rect
        x="306"
        y="52"
        width="296"
        height="94"
        rx="4"
        fill="var(--wash)"
        stroke="var(--graph-axis)"
        strokeWidth="1.5"
      />
      {/* 40 mm minimum cover durability line */}
      <line
        x1="306"
        y1="76"
        x2="602"
        y2="76"
        stroke={
          coverShallow ? "var(--legend-secondary)" : "var(--legend-tertiary)"
        }
        strokeWidth="1.2"
        strokeDasharray="4 3"
      />
      <text
        x="598"
        y="73"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={coverShallow ? "var(--alert-ink)" : "var(--avail-ink)"}
      >
        40 mm cover spec
      </text>

      {/* Longitudinal reinforcing bars */}
      {[356, 406, 456, 506, 556].map((bx) => (
        <circle
          key={bx}
          cx={bx}
          cy={rebarY}
          r="6"
          fill={coverShallow ? "var(--alert-bg)" : "var(--graph-axis)"}
          stroke={
            coverShallow
              ? "var(--legend-secondary)"
              : coverScanned
                ? "var(--pine)"
                : "var(--graph-text)"
          }
          strokeWidth={coverShallow ? "2" : "1.4"}
        />
      ))}

      {/* Cover depth indicator arrow */}
      {coverScanned && (
        <>
          <line
            x1="315"
            y1="52"
            x2="315"
            y2={rebarY - 6}
            stroke={coverShallow ? "var(--legend-secondary)" : "var(--pine)"}
            strokeWidth="1.6"
          />
          <text
            x="320"
            y={coverShallow ? "62" : "70"}
            fontSize="8"
            fontWeight="700"
            fill={coverShallow ? "var(--alert-ink)" : "var(--ok-ink)"}
          >
            {minCoverMm !== null ? `${minCoverMm.toFixed(0)}mm` : ""}
          </text>
        </>
      )}

      {/* UPV Direct-Transmission Transducers (Tx left, Rx right) */}
      <rect
        x="294"
        y="108"
        width="12"
        height="24"
        rx="2"
        fill={themeFill(upvState)}
        stroke={adaptiveThemeStroke(upvState)}
        strokeWidth="1.4"
      />
      <rect
        x="602"
        y="108"
        width="12"
        height="24"
        rx="2"
        fill={themeFill(upvState)}
        stroke={adaptiveThemeStroke(upvState)}
        strokeWidth="1.4"
      />
      <text
        x="300"
        y="143"
        textAnchor="middle"
        fontSize="8"
        fill="var(--muted)"
      >
        Tx
      </text>
      <text
        x="608"
        y="143"
        textAnchor="middle"
        fontSize="8"
        fill="var(--muted)"
      >
        Rx
      </text>

      {/* Ultrasonic wave path across 250 mm slab */}
      {upvHoneycomb ? (
        <>
          {/* Localized honeycomb void pocket ONLY when UPV reveals < 3.5 km/s */}
          <ellipse
            cx="454"
            cy="120"
            rx="44"
            ry="18"
            fill="var(--alert-bg)"
            stroke="var(--legend-secondary)"
            strokeWidth="1.5"
            strokeDasharray="3 2"
          />
          <circle
            cx="436"
            cy="118"
            r="4"
            fill="var(--paper)"
            stroke="var(--legend-secondary)"
          />
          <circle
            cx="452"
            cy="124"
            r="5"
            fill="var(--paper)"
            stroke="var(--legend-secondary)"
          />
          <circle
            cx="470"
            cy="116"
            r="4.2"
            fill="var(--paper)"
            stroke="var(--legend-secondary)"
          />
          <circle
            cx="458"
            cy="112"
            r="3.2"
            fill="var(--paper)"
            stroke="var(--legend-secondary)"
          />
          <path
            d="M306,120 L404,120 Q454,96 504,120 L602,120"
            fill="none"
            stroke="var(--legend-secondary)"
            strokeWidth="1.8"
            strokeDasharray="4 3"
          />
          <text
            x="454"
            y="142"
            textAnchor="middle"
            fontSize="8.5"
            fontWeight="700"
            fill="var(--alert-ink)"
          >
            HONEYCOMB VOID (Zone B2)
          </text>
        </>
      ) : (
        <line
          x1="306"
          y1="120"
          x2="602"
          y2="120"
          stroke={
            upvRun ? adaptiveThemeStroke(upvState) : "var(--graph-border)"
          }
          strokeWidth={upvRun ? "2" : "1.3"}
          strokeDasharray={upvRun ? "8 4" : "3 4"}
        />
      )}

      {/* Slab NDT summary footer */}
      <rect
        x="298"
        y="156"
        width="150"
        height="38"
        rx="5"
        fill={themeFill(coverState)}
        stroke={adaptiveThemeStroke(coverState)}
      />
      <text
        x="373"
        y="172"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Rebar Cover Meter
      </text>
      <text
        x="373"
        y="186"
        textAnchor="middle"
        fontSize="9.2"
        fontWeight="700"
        fill={themeInk(coverState)}
      >
        {!coverScanned
          ? "Not scanned"
          : coverShallow
            ? `${minCoverMm?.toFixed(1) ?? "<40"} mm SHALLOW!`
            : `${minCoverMm?.toFixed(1) ?? "≥40"} mm OK`}
      </text>

      <rect
        x="458"
        y="156"
        width="152"
        height="38"
        rx="5"
        fill={themeFill(upvState)}
        stroke={adaptiveThemeStroke(upvState)}
      />
      <text
        x="534"
        y="172"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        UPV Consolidation
      </text>
      <text
        x="534"
        y="186"
        textAnchor="middle"
        fontSize="9.2"
        fontWeight="700"
        fill={themeInk(upvState)}
      >
        {!upvRun
          ? "Not run"
          : upvHoneycomb
            ? `${upvKmS?.toFixed(2) ?? "<3.5"} km/s VOID!`
            : upvModerate
              ? `${upvKmS?.toFixed(2) ?? "3.9"} km/s porous`
              : `${upvKmS?.toFixed(2) ?? "4.3"} km/s dense`}
      </text>
    </>
  );

  return {
    heading: "Synthetic concrete compression press & mock slab NDT schematic",
    caption:
      "Synthetic teaching model tracking cylinder curing, planarity, safety shield, compression fracture mode, rebar cover depth, and direct-transmission UPV consolidation.",
    badges,
    svg,
  };
}

/* 4. Microgrid Inverter Sync & Protective Relay Triage ---------------------- */

export function buildMicrogridRelayView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic microgrid tie & relay bench");
  const lotoRow =
    bench.get("LOTO & relay settings (25 / 87B)") ?? "not verified";
  const vfRow =
    bench.get("Bus A / Bus B voltage & frequency") ?? "not measured";
  const syncRow =
    bench.get("Synchroscope phase angle (Relay 25)") ?? "not measured";
  const breakerRow =
    bench.get("Bus-tie breaker 52-T status") ?? "OPEN (pre-sync standby)";
  const relayRow = bench.get("Differential relay 87B probe") ?? "not probed";
  const ctRow = bench.get("CT secondary polarity check") ?? "not inspected";
  const droopRow = bench.get("Parallel Q–V droop VAR sharing") ?? "not audited";

  const lotoEntry = latestActionEntry(
    run.log,
    "verify_loto_and_relay_settings",
  );
  const lotoEvent = lotoEntry?.events.find((e) => e.kind === "readout");
  const vfEntry = latestActionEntry(run.log, "check_bus_voltage_and_frequency");
  const vfEvent = vfEntry?.events.find((e) => e.kind === "readout");
  const syncEntry = latestActionEntry(
    run.log,
    "measure_synchroscope_phase_angle",
  );
  const syncEvent = syncEntry?.events.find((e) => e.kind === "readout");
  const relayEntry = latestActionEntry(run.log, "probe_differential_relay_87b");
  const relayEvent = relayEntry?.events.find((e) => e.kind === "readout");
  const ctEntry = latestActionEntry(run.log, "inspect_ct_secondary_polarity");
  const ctEvent = ctEntry?.events.find((e) => e.kind === "readout");
  const droopEntry = latestActionEntry(
    run.log,
    "audit_parallel_droop_var_sharing",
  );
  const droopEvent = droopEntry?.events.find((e) => e.kind === "readout");

  const lotoVerified =
    booleanField(lotoEvent?.data, "loto_cleared") === true ||
    lotoRow.startsWith("VERIFIED");

  const vfChecked = vfRow !== "not measured" || Boolean(vfEvent);
  const busAV =
    numericField(vfEvent?.data, "bus_a_v") ??
    parseRegexNumber(vfRow, /A\s+(\d+(?:\.\d+)?)\s*V/);
  const busAHZ =
    numericField(vfEvent?.data, "bus_a_hz") ??
    parseRegexNumber(
      vfRow,
      /A\s+\d+(?:\.\d+)?\s*V\s*\/\s*(\d+(?:\.\d+)?)\s*Hz/,
    );
  const busBV =
    numericField(vfEvent?.data, "bus_b_v") ??
    parseRegexNumber(vfRow, /B\s+(\d+(?:\.\d+)?)\s*V/);
  const busBHZ =
    numericField(vfEvent?.data, "bus_b_hz") ??
    parseRegexNumber(
      vfRow,
      /B\s+\d+(?:\.\d+)?\s*V\s*\/\s*(\d+(?:\.\d+)?)\s*Hz/,
    );

  const syncChecked = syncRow !== "not measured" || Boolean(syncEvent);
  const deltaTheta =
    numericField(syncEvent?.data, "delta_theta_deg") ??
    parseRegexNumber(syncRow, /Δθ\s*=\s*(-?\d+(?:\.\d+)?)°/);
  const syncInSyncFlag = booleanField(syncEvent?.data, "in_sync");
  const outOfSync =
    syncChecked &&
    (syncInSyncFlag === false ||
      (deltaTheta !== null && Math.abs(deltaTheta) > 10.0) ||
      syncRow.includes("OUT OF SYNC"));

  const breakerClosed = breakerRow.startsWith("CLOSED");
  const tripOutOfPhase =
    breakerRow.includes("LOCKOUT") || breakerRow.includes("out-of-phase");
  const trip87b = breakerRow.includes("TRIPPED ON 87B");
  const standbySecured = breakerRow.includes("verified safe standby");

  const relayProbed = relayRow !== "not probed" || Boolean(relayEvent);
  const idiffPu =
    numericField(relayEvent?.data, "idiff_pu") ??
    parseRegexNumber(relayRow, /\|Idiff\|\s*=\s*(\d+(?:\.\d+)?)\s*pu/);
  const relayTripFlag = booleanField(relayEvent?.data, "trip_asserted");
  const relayBalancedFlag = booleanField(relayEvent?.data, "balanced");
  const relay87bAlert =
    (relayProbed &&
      (relayTripFlag === true ||
        relayBalancedFlag === false ||
        (idiffPu !== null && idiffPu >= 0.25) ||
        relayRow.includes("NUISANCE TRIP"))) ||
    trip87b;

  const ctInspected = ctRow !== "not inspected" || Boolean(ctEvent);
  const ctBAngle =
    numericField(ctEvent?.data, "ct_b_angle_deg") ??
    parseRegexNumber(ctRow, /CT-B\s+([+-]?\d+(?:\.\d+)?)°/);
  const ctBInvertedFlag = booleanField(ctEvent?.data, "ct_b_inverted");
  const ctInverted =
    ctInspected &&
    (ctBInvertedFlag === true ||
      (ctBAngle !== null && Math.abs(ctBAngle) > 90) ||
      ctRow.includes("INVERTED"));

  const droopAudited = droopRow !== "not audited" || Boolean(droopEvent);
  const parallelActive =
    booleanField(droopEvent?.data, "parallel_active") ??
    (droopAudited && droopRow.includes("QA "));
  const qA =
    numericField(droopEvent?.data, "q_a_kvar") ??
    parseRegexNumber(droopRow, /QA\s+([+-]?\d+(?:\.\d+)?)\s*kVAR/);
  const qB =
    numericField(droopEvent?.data, "q_b_kvar") ??
    parseRegexNumber(droopRow, /QB\s+([+-]?\d+(?:\.\d+)?)\s*kVAR/);
  const qCirc =
    numericField(droopEvent?.data, "q_circ_kvar") ??
    parseRegexNumber(droopRow, /Qcirc\s*[±+-]?(\d+(?:\.\d+)?)\s*kVAR/);
  const vrefOffsetPct =
    numericField(droopEvent?.data, "vref_offset_pct") ??
    parseRegexNumber(droopRow, /([+-]?\d+(?:\.\d+)?)%\s*(?:mismatch|—)/);
  const circVarFlag = booleanField(droopEvent?.data, "circulating_var_fault");
  const opposingQ = booleanField(droopEvent?.data, "opposing_q_signs");
  const circVarAlert =
    droopAudited &&
    (circVarFlag === true ||
      opposingQ === true ||
      (qCirc !== null && Math.abs(qCirc) > 10.0) ||
      (vrefOffsetPct !== null && Math.abs(vrefOffsetPct) > 0.5) ||
      droopRow.includes("CIRCULATING") ||
      droopRow.includes("mismatch"));

  const breakerState: BadgeState =
    tripOutOfPhase || trip87b
      ? "alert"
      : breakerClosed || standbySecured || lotoVerified
        ? "ok"
        : "neutral";
  const syncState: BadgeState = !syncChecked
    ? "neutral"
    : outOfSync
      ? "alert"
      : "ok";
  const relayState: BadgeState =
    !relayProbed && !trip87b ? "neutral" : relay87bAlert ? "alert" : "ok";
  const ctState: BadgeState = !ctInspected
    ? "neutral"
    : ctInverted
      ? "alert"
      : "ok";
  const droopState: BadgeState = !droopAudited
    ? "neutral"
    : circVarAlert
      ? "alert"
      : "ok";

  const badges: StatusBadge[] = [
    {
      label: tripOutOfPhase
        ? "52-T: TRIPPED LOCKOUT (50/51)"
        : trip87b
          ? "52-T: TRIPPED ON 87B"
          : breakerClosed
            ? "52-T: CLOSED (parallel)"
            : standbySecured
              ? "52-T: OPEN (safe standby)"
              : lotoVerified
                ? "LOTO: verified · 52-T OPEN"
                : "LOTO: unchecked · 52-T OPEN",
      state: breakerState,
    },
    {
      label: !syncChecked
        ? "Relay 25 Δθ: not measured"
        : outOfSync
          ? `Relay 25: Δθ ${deltaTheta !== null ? `${deltaTheta.toFixed(1)}°` : ">10°"} (OUT OF SYNC)`
          : `Relay 25: Δθ ${deltaTheta !== null ? `${deltaTheta.toFixed(1)}°` : "≤10°"} (IN SYNC)`,
      state: syncState,
    },
    {
      label:
        !relayProbed && !trip87b
          ? "Relay 87B: not probed"
          : relay87bAlert
            ? `Relay 87B: |Idiff| ${idiffPu !== null ? `${idiffPu.toFixed(3)} pu` : ">0.25"} (TRIP)`
            : idiffPu !== null && idiffPu === 0
              ? "Relay 87B: 0.000 pu (standby)"
              : `Relay 87B: |Idiff| ${idiffPu !== null ? `${idiffPu.toFixed(3)} pu` : "<0.05"} (balanced)`,
      state: relayState,
    },
    {
      label: !ctInspected
        ? "CT polarity: not inspected"
        : ctInverted
          ? `CT-B: ${ctBAngle !== null ? `${ctBAngle.toFixed(1)}°` : "180°"} (INVERTED)`
          : "CT-A / CT-B: 0° aligned",
      state: ctState,
    },
    {
      label: !droopAudited
        ? "Q–V droop: not audited"
        : circVarAlert
          ? parallelActive
            ? `Droop: Qcirc ±${qCirc !== null ? Math.abs(qCirc).toFixed(1) : "42"} kVAR (CIRCULATING)`
            : `Droop: Vref,B +${vrefOffsetPct !== null ? vrefOffsetPct.toFixed(1) : "4.0"}% (MISMATCH)`
          : parallelActive && qA !== null && qB !== null
            ? `Droop: QA ${qA >= 0 ? "+" : ""}${qA.toFixed(1)} / QB ${qB >= 0 ? "+" : ""}${qB.toFixed(1)} kVAR`
            : "Droop: Vref matched (4% slope)",
      state: droopState,
    },
  ];

  // Synchroscope dial geometry: center (507, 102), radius 50; 0° at 12 o'clock (-90° SVG)
  const dialCx = 507;
  const dialCy = 102;
  const dialR = 50;
  const clampedAngleDeg =
    deltaTheta !== null ? Math.max(-85, Math.min(85, deltaTheta)) : 0;
  const needleRad = ((clampedAngleDeg - 90) * Math.PI) / 180;
  const needleX = dialCx + 41 * Math.cos(needleRad);
  const needleY = dialCy + 41 * Math.sin(needleRad);

  // Bipolar Q-V bar scale: zero axis x=212, ±55 kVAR -> ±96 px
  const qZeroX = 212;
  const qBarPixels = (val: number | null) =>
    val !== null ? Math.max(-96, Math.min(96, (val / 55) * 96)) : 0;
  const qAPx = parallelActive ? qBarPixels(qA) : 0;
  const qBPx = parallelActive ? qBarPixels(qB) : 0;

  const svg = (
    <>
      {/* Top-Left: Dual-Inverter AC Bus, CTs, 52-T Tie Breaker, & 87B Relay */}
      <rect
        x="14"
        y="16"
        width="364"
        height="110"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          breakerState === "alert" ||
            relayState === "alert" ||
            ctState === "alert"
            ? "alert"
            : breakerState,
        )}
        strokeWidth="1.6"
      />
      <text
        x="196"
        y="33"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Dual-Inverter 480 V AC Bus & 52-T Tie
      </text>

      {/* Inverter A / Bus A */}
      <rect
        x="24"
        y="42"
        width="84"
        height="52"
        rx="5"
        fill={themeFill(vfChecked ? "ok" : "neutral")}
        stroke={adaptiveThemeStroke(vfChecked ? "ok" : "neutral")}
        strokeWidth="1.5"
      />
      <text
        x="66"
        y="57"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Inverter A
      </text>
      <text
        x="66"
        y="71"
        textAnchor="middle"
        fontSize="8.8"
        fill="var(--ok-ink)"
      >
        {busAV !== null ? `${busAV.toFixed(1)} V` : "Bus A"}
      </text>
      <text
        x="66"
        y="84"
        textAnchor="middle"
        fontSize="8.5"
        fill="var(--muted)"
      >
        {busAHZ !== null ? `${busAHZ.toFixed(2)} Hz` : "V/f pending"}
      </text>

      {/* Inverter B / Bus B */}
      <rect
        x="284"
        y="42"
        width="84"
        height="52"
        rx="5"
        fill={themeFill(vfChecked ? "ok" : "neutral")}
        stroke={adaptiveThemeStroke(vfChecked ? "ok" : "neutral")}
        strokeWidth="1.5"
      />
      <text
        x="326"
        y="57"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Inverter B
      </text>
      <text
        x="326"
        y="71"
        textAnchor="middle"
        fontSize="8.8"
        fill="var(--ok-ink)"
      >
        {busBV !== null ? `${busBV.toFixed(1)} V` : "Bus B"}
      </text>
      <text
        x="326"
        y="84"
        textAnchor="middle"
        fontSize="8.5"
        fill="var(--muted)"
      >
        {busBHZ !== null ? `${busBHZ.toFixed(2)} Hz` : "V/f pending"}
      </text>

      {/* Bus conductors & CT-A / CT-B rings */}
      <line
        x1="108"
        y1="66"
        x2="168"
        y2="66"
        stroke="var(--graph-axis)"
        strokeWidth="2.4"
      />
      <line
        x1="224"
        y1="66"
        x2="284"
        y2="66"
        stroke="var(--graph-axis)"
        strokeWidth="2.4"
      />

      {/* CT-A */}
      <circle
        cx="142"
        cy="66"
        r="9"
        fill="var(--paper)"
        stroke={ctInspected ? "var(--pine)" : "var(--graph-border)"}
        strokeWidth="1.8"
      />
      <circle cx="136" cy="59" r="2.2" fill="var(--pine)" />
      <text x="142" y="51" textAnchor="middle" fontSize="8" fill="var(--muted)">
        CT-A
      </text>

      {/* CT-B (highlights 180° reversal ONLY when inspected & inverted) */}
      <circle
        cx="250"
        cy="66"
        r="9"
        fill={ctInverted ? "var(--alert-bg)" : "var(--paper)"}
        stroke={
          ctInverted
            ? "var(--legend-secondary)"
            : ctInspected
              ? "var(--pine)"
              : "var(--graph-border)"
        }
        strokeWidth="1.8"
      />
      <circle
        cx={ctInverted ? "244" : "256"}
        cy="59"
        r="2.4"
        fill={ctInverted ? "var(--legend-secondary)" : "var(--pine)"}
      />
      <text
        x="250"
        y="51"
        textAnchor="middle"
        fontSize="8"
        fontWeight={ctInverted ? "700" : "400"}
        fill={ctInverted ? "var(--alert-ink)" : "var(--muted)"}
      >
        {ctInverted ? "CT-B 180°!" : "CT-B"}
      </text>

      {/* Bus-tie Breaker 52-T */}
      <rect
        x="168"
        y="50"
        width="56"
        height="32"
        rx="4"
        fill={themeFill(breakerState)}
        stroke={adaptiveThemeStroke(breakerState)}
        strokeWidth="1.6"
      />
      {breakerClosed ? (
        <line
          x1="174"
          y1="66"
          x2="218"
          y2="66"
          stroke="var(--pine)"
          strokeWidth="2.8"
        />
      ) : (
        <>
          <circle
            cx="178"
            cy="66"
            r="2.4"
            fill={adaptiveThemeStroke(breakerState)}
          />
          <circle
            cx="214"
            cy="66"
            r="2.4"
            fill={adaptiveThemeStroke(breakerState)}
          />
          <line
            x1="178"
            y1="66"
            x2="208"
            y2="55"
            stroke={adaptiveThemeStroke(breakerState)}
            strokeWidth="2.2"
          />
        </>
      )}
      <text
        x="196"
        y="78"
        textAnchor="middle"
        fontSize="8.2"
        fontWeight="700"
        fill={themeInk(breakerState)}
      >
        {tripOutOfPhase || trip87b
          ? "52-T TRIP"
          : breakerClosed
            ? "52-T CLOSED"
            : "52-T OPEN"}
      </text>

      {/* 87B Differential Relay box linked to CT-A & CT-B */}
      <polyline
        points="142,75 142,107 154,107"
        fill="none"
        stroke={adaptiveThemeStroke(relayState)}
        strokeWidth="1.3"
      />
      <polyline
        points="250,75 250,107 238,107"
        fill="none"
        stroke={adaptiveThemeStroke(ctInverted ? "alert" : relayState)}
        strokeWidth="1.3"
      />
      <rect
        x="154"
        y="94"
        width="84"
        height="24"
        rx="4"
        fill={themeFill(relayState)}
        stroke={adaptiveThemeStroke(relayState)}
        strokeWidth="1.4"
      />
      <text
        x="196"
        y="109"
        textAnchor="middle"
        fontSize="8.8"
        fontWeight="700"
        fill={themeInk(relayState)}
      >
        {!relayProbed && !trip87b
          ? "87B: standby"
          : relay87bAlert
            ? `87B: ${idiffPu !== null ? `${idiffPu.toFixed(2)}pu` : "TRIP"}!`
            : `87B: ${idiffPu !== null ? `${idiffPu.toFixed(3)}pu` : "OK"}`}
      </text>

      {/* Bottom-Left: Parallel Q-V Droop VAR Sharing Bars */}
      <rect
        x="14"
        y="132"
        width="364"
        height="72"
        rx="8"
        fill={themeFill(droopState)}
        stroke={adaptiveThemeStroke(droopState)}
        strokeWidth="1.5"
      />
      <text
        x="196"
        y="147"
        textAnchor="middle"
        fontSize="9.8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Parallel Q–V Droop VAR Sharing (kVAR)
      </text>

      {/* Track & center zero line */}
      <rect
        x="114"
        y="154"
        width="196"
        height="11"
        rx="2"
        fill="var(--paper)"
        stroke="var(--graph-border)"
      />
      <rect
        x="114"
        y="170"
        width="196"
        height="11"
        rx="2"
        fill="var(--paper)"
        stroke="var(--graph-border)"
      />
      <line
        x1={qZeroX}
        y1="152"
        x2={qZeroX}
        y2="183"
        stroke="var(--graph-axis)"
        strokeWidth="1.2"
      />
      <text
        x="108"
        y="163"
        textAnchor="end"
        fontSize="8.8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Inv A (QA)
      </text>
      <text
        x="108"
        y="179"
        textAnchor="end"
        fontSize="8.8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Inv B (QB)
      </text>

      {parallelActive && qAPx !== 0 && (
        <rect
          x={qAPx >= 0 ? qZeroX : qZeroX + qAPx}
          y="155"
          width={Math.max(3, Math.abs(qAPx))}
          height="9"
          rx="1.5"
          fill={circVarAlert ? "var(--legend-secondary)" : "var(--pine)"}
        />
      )}
      {parallelActive && qBPx !== 0 && (
        <rect
          x={qBPx >= 0 ? qZeroX : qZeroX + qBPx}
          y="171"
          width={Math.max(3, Math.abs(qBPx))}
          height="9"
          rx="1.5"
          fill={circVarAlert ? "var(--legend-secondary)" : "var(--pine)"}
        />
      )}
      <text
        x="316"
        y="163"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(droopState)}
      >
        {parallelActive && qA !== null
          ? `${qA >= 0 ? "+" : ""}${qA.toFixed(1)}`
          : "—"}
      </text>
      <text
        x="316"
        y="179"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(droopState)}
      >
        {parallelActive && qB !== null
          ? `${qB >= 0 ? "+" : ""}${qB.toFixed(1)}`
          : "—"}
      </text>
      <text
        x="196"
        y="196"
        textAnchor="middle"
        fontSize="8.8"
        fontWeight="700"
        fill={themeInk(droopState)}
      >
        {!droopAudited
          ? "Audit Q–V droop under parallel tie or standby"
          : circVarAlert
            ? parallelActive
              ? `Qcirc ±${qCirc !== null ? Math.abs(qCirc).toFixed(1) : "42"} kVAR (opposing VAR signs!)`
              : `Standby Vref,B +${vrefOffsetPct?.toFixed(1) ?? "4.0"}% offset`
            : parallelActive
              ? `Balanced VAR sharing (Qcirc ${qCirc !== null ? `${qCirc >= 0 ? "+" : ""}${qCirc.toFixed(1)}` : "0.0"} kVAR)`
              : "Standby Vref matched (4.0% slope)"}
      </text>

      {/* Right: Relay 25 Synchroscope Phase-Angle Dial */}
      <rect
        x="388"
        y="16"
        width="238"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          !syncChecked ? "neutral" : outOfSync ? "alert" : "ok",
        )}
        strokeWidth="1.8"
      />
      <text
        x="507"
        y="34"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Relay 25 Synchroscope (Δθ)
      </text>

      {/* Dial face */}
      <circle
        cx={dialCx}
        cy={dialCy}
        r={dialR}
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
        strokeWidth="1.6"
      />
      {/* ±10° safe sync window wedge at 12 o'clock */}
      <path
        d={`M ${dialCx} ${dialCy} L ${(dialCx + dialR * Math.cos((-100 * Math.PI) / 180)).toFixed(1)} ${(dialCy + dialR * Math.sin((-100 * Math.PI) / 180)).toFixed(1)} A ${dialR} ${dialR} 0 0 1 ${(dialCx + dialR * Math.cos((-80 * Math.PI) / 180)).toFixed(1)} ${(dialCy + dialR * Math.sin((-80 * Math.PI) / 180)).toFixed(1)} Z`}
        fill="var(--ok-bg)"
        fillOpacity="0.9"
      />
      {/* Reference tick labels */}
      <text
        x={dialCx}
        y={dialCy - dialR - 4}
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill="var(--ok-ink)"
      >
        0° (±10°)
      </text>
      <text
        x={dialCx - dialR - 8}
        y={dialCy + 3}
        textAnchor="end"
        fontSize="8"
        fill="var(--muted)"
      >
        −90°
      </text>
      <text
        x={dialCx + dialR + 8}
        y={dialCy + 3}
        fontSize="8"
        fill="var(--muted)"
      >
        +90°
      </text>
      <line
        x1={dialCx}
        y1={dialCy - dialR}
        x2={dialCx}
        y2={dialCy - dialR + 8}
        stroke="var(--pine)"
        strokeWidth="1.5"
      />

      {/* Synchroscope pointer */}
      {syncChecked ? (
        <>
          <line
            x1={dialCx}
            y1={dialCy}
            x2={needleX.toFixed(1)}
            y2={needleY.toFixed(1)}
            stroke={outOfSync ? "var(--legend-secondary)" : "var(--pine)"}
            strokeWidth="2.8"
            strokeLinecap="round"
          />
          <circle
            cx={dialCx}
            cy={dialCy}
            r="4.5"
            fill={outOfSync ? "var(--legend-secondary)" : "var(--pine)"}
          />
        </>
      ) : (
        <>
          <line
            x1={dialCx}
            y1={dialCy}
            x2={dialCx}
            y2={dialCy - 36}
            stroke="var(--muted)"
            strokeWidth="1.6"
            strokeDasharray="4 3"
          />
          <circle cx={dialCx} cy={dialCy} r="4" fill="var(--muted)" />
        </>
      )}

      <text
        x={dialCx}
        y="174"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill={
          outOfSync
            ? "var(--alert-ink)"
            : syncChecked
              ? "var(--ok-ink)"
              : "var(--graph-text)"
        }
      >
        {!syncChecked
          ? "Δθ awaiting Relay 25 read"
          : outOfSync
            ? `Δθ = ${deltaTheta !== null ? `${deltaTheta.toFixed(1)}°` : ">10°"} · OUT OF SYNC`
            : `Δθ = ${deltaTheta !== null ? `${deltaTheta.toFixed(1)}°` : "≤10°"} · IN SYNC`}
      </text>
      <text
        x={dialCx}
        y="191"
        textAnchor="middle"
        fontSize="9"
        fill="var(--muted)"
      >
        LOTO: {lotoVerified ? "verified" : "pending"} · Close cap ≤ 10°
      </text>
    </>
  );

  return {
    heading: "Synthetic two-inverter AC microgrid sync & 87B relay schematic",
    caption:
      "Synthetic teaching model displaying Bus A/B V/f metering, Relay 25 synchroscope angle Δθ, tie breaker 52-T, 87B differential CT polarity, and parallel Q–V droop sharing.",
    badges,
    svg,
  };
}

/* 5. Enzyme Kinetics & UV-Vis 340 nm Unknown Triage ------------------------- */

export function buildEnzymeUvVisView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic enzyme kinetics & UV-Vis bench");
  const blankRow = bench.get("340 nm buffer blank") ?? "not zeroed";
  const tempRow =
    bench.get("Peltier block temperature") ?? "21.0 °C (unequilibrated)";
  const sweepRow = bench.get("Substrate velocity sweep") ?? "not run";
  const progressRow = bench.get("Progress curve (0–180 s)") ?? "not run";
  const enzRow = bench.get("1:4 enzyme proportionality") ?? "not run";
  const beerRow = bench.get("Beer–Lambert 2× / 0.2 cm check") ?? "not run";
  const lbRow = bench.get("Lineweaver–Burk comparison") ?? "not run";
  const lampRow = bench.get("Lamp shutdown & cuvette rinse") ?? "lamp active";

  const blankEntry = latestActionEntry(run.log, "zero_spectrophotometer_blank");
  const blankEvent = blankEntry?.events.find((e) => e.kind === "readout");
  const tempEntry = latestActionEntry(
    run.log,
    "equilibrate_cuvette_block_temp",
  );
  const tempEvent = tempEntry?.events.find(
    (e) => e.kind === "info" || e.kind === "consequence",
  );
  const sweepEntry = latestActionEntry(run.log, "run_substrate_velocity_sweep");
  const sweepEvent = sweepEntry?.events.find((e) => e.kind === "readout");
  const progressEntry = latestActionEntry(
    run.log,
    "inspect_progress_curve_linearity",
  );
  const progressEvent = progressEntry?.events.find((e) => e.kind === "readout");
  const enzEntry = latestActionEntry(
    run.log,
    "run_enzyme_concentration_proportionality",
  );
  const enzEvent = enzEntry?.events.find((e) => e.kind === "readout");
  const beerEntry = latestActionEntry(
    run.log,
    "run_beer_lambert_dilution_check",
  );
  const beerEvent = beerEntry?.events.find((e) => e.kind === "readout");
  const lbEntry = latestActionEntry(
    run.log,
    "compare_lineweaver_burk_intercepts",
  );
  const lbEvent = lbEntry?.events.find((e) => e.kind === "readout");
  const lampEntry = latestActionEntry(
    run.log,
    "shut_down_lamp_and_rinse_cuvette",
  );
  const lampEvent = lampEntry?.events.find((e) => e.kind === "info");

  const blankZeroed = blankRow === "zeroed" || Boolean(blankEvent);
  const tempC =
    numericField(tempEvent?.data, "temp_c") ?? parseFirstNumber(tempRow) ?? 21;
  const denatured =
    booleanField(tempEvent?.data, "denatured") === true ||
    tempRow.includes("DENATURED");
  const tempEquil =
    !denatured &&
    (booleanField(tempEvent?.data, "in_band") === true ||
      tempRow.includes("(equilibrated)"));

  const sweepRun = sweepRow !== "not run" || Boolean(sweepEvent);
  const appKm =
    numericField(sweepEvent?.data, "apparent_km_um") ??
    parseRegexNumber(sweepRow, /Km_app\s*=\s*(\d+(?:\.\d+)?)/);
  const appVmax =
    numericField(sweepEvent?.data, "apparent_vmax_um_min") ??
    parseRegexNumber(sweepRow, /Vmax_app\s*=\s*(\d+(?:\.\d+)?)/);
  const maxA340 =
    numericField(sweepEvent?.data, "max_a340_au") ??
    numericField(beerEvent?.data, "a340_1cm_1x_au") ??
    parseRegexNumber(sweepRow, /A340\s*=\s*(\d+(?:\.\d+)?)/) ??
    parseRegexNumber(beerRow, /A\s*=\s*(\d+(?:\.\d+)?)/);
  const sweepStatus = stringField(sweepEvent?.data, "sweep_status") ?? "";

  const progressChecked = progressRow !== "not run" || Boolean(progressEvent);
  const r2_60 =
    numericField(progressEvent?.data, "r2_0_60s") ??
    parseRegexNumber(progressRow, /R²[^=]*=\s*(\d+(?:\.\d+)?)/);
  const slopeRatio =
    numericField(progressEvent?.data, "late_to_initial_slope_ratio") ??
    (() => {
      const pct = parseRegexNumber(
        progressRow,
        /late\/init\s*=\s*(\d+(?:\.\d+)?)%/,
      );
      return pct !== null ? pct / 100 : null;
    })();
  const linearWindowFlag = booleanField(
    progressEvent?.data,
    "linear_initial_window",
  );
  const progressCurved =
    progressChecked &&
    (linearWindowFlag === false ||
      (slopeRatio !== null && slopeRatio < 0.75) ||
      (r2_60 !== null && r2_60 < 0.995) ||
      progressRow.includes("CURVED"));

  const enzChecked = enzRow !== "not run" || Boolean(enzEvent);
  const enzRecRatio =
    numericField(enzEvent?.data, "recovery_ratio") ??
    parseRegexNumber(enzRow, /=\s*(\d+(?:\.\d+)?)×/);
  const enzPropFlag = booleanField(enzEvent?.data, "proportional_at_1x");
  const enzDepletion =
    enzChecked &&
    (enzPropFlag === false ||
      (enzRecRatio !== null && enzRecRatio > 1.2) ||
      enzRow.includes("DEPLETION"));

  const beerChecked = beerRow !== "not run" || Boolean(beerEvent);
  const ratio1cm =
    numericField(beerEvent?.data, "dilution_ratio_1cm") ??
    parseRegexNumber(beerRow, /1 cm 2×=(\d+(?:\.\d+)?)×/);
  const ratio02cm =
    numericField(beerEvent?.data, "dilution_ratio_02cm") ??
    parseRegexNumber(beerRow, /0\.2 cm 2×=(\d+(?:\.\d+)?)×/);
  const linear1cmFlag = booleanField(beerEvent?.data, "linear_1cm");

  const highAbsAlert =
    sweepRun &&
    ((maxA340 !== null && maxA340 >= 1.95) ||
      sweepStatus === "high-absorbance-ceiling-alert");
  const strayLightAlert =
    (beerChecked &&
      (linear1cmFlag === false ||
        (ratio1cm !== null && ratio1cm < 1.85) ||
        beerRow.includes("STRAY LIGHT"))) ||
    highAbsAlert;
  const elevatedKm =
    sweepRun &&
    !highAbsAlert &&
    ((appKm !== null && appKm >= 24.0) ||
      sweepStatus === "elevated-apparent-km");

  const lbChecked = lbRow !== "not run" || Boolean(lbEvent);
  const lbYRatio =
    numericField(lbEvent?.data, "y_intercept_ratio_vs_ref") ??
    parseRegexNumber(lbRow, /y-int=(\d+(?:\.\d+)?)×/);
  const lbSlopeRatio =
    numericField(lbEvent?.data, "slope_ratio_vs_ref") ??
    parseRegexNumber(lbRow, /slope=(\d+(?:\.\d+)?)×/);
  const lbR2 =
    numericField(lbEvent?.data, "lb_r2") ??
    parseRegexNumber(lbRow, /R²=(\d+(?:\.\d+)?)/);
  const lbPattern = stringField(lbEvent?.data, "pattern") ?? "";
  const lbCompetitive =
    lbChecked &&
    (lbPattern === "competitive-km-shift-shared-y-intercept" ||
      (lbYRatio !== null &&
        lbYRatio >= 0.88 &&
        lbYRatio <= 1.12 &&
        lbSlopeRatio !== null &&
        lbSlopeRatio >= 1.65 &&
        (lbR2 === null || lbR2 >= 0.996)));
  const lbShifted =
    lbChecked &&
    !lbCompetitive &&
    (lbPattern === "intercept-shift-or-curvature" ||
      (lbYRatio !== null && (lbYRatio < 0.88 || lbYRatio > 1.12)));

  const lampStandby =
    lampRow.includes("completed") ||
    stringField(lampEvent?.data, "lamp_status") === "off";

  const setupState: BadgeState = denatured
    ? "alert"
    : blankZeroed && tempEquil
      ? "ok"
      : blankZeroed || tempEquil
        ? "warn"
        : "neutral";
  const sweepState: BadgeState = !sweepRun
    ? "neutral"
    : highAbsAlert || denatured
      ? "alert"
      : elevatedKm
        ? "warn"
        : "ok";
  const progState: BadgeState =
    !progressChecked && !enzChecked
      ? "neutral"
      : progressCurved || enzDepletion
        ? "alert"
        : "ok";
  const beerState: BadgeState = !beerChecked
    ? "neutral"
    : strayLightAlert
      ? "alert"
      : "ok";
  const lbState: BadgeState = lbChecked
    ? lbCompetitive || lbShifted
      ? "alert"
      : "ok"
    : lampStandby
      ? "ok"
      : "neutral";

  const badges: StatusBadge[] = [
    {
      label: denatured
        ? `Block: ${tempC.toFixed(1)} °C (DENATURED)`
        : blankZeroed && tempEquil
          ? `340 nm blank OK · ${tempC.toFixed(1)} °C`
          : blankZeroed || tempEquil
            ? `Blank ${blankZeroed ? "OK" : "unzeroed"} · ${tempC.toFixed(1)} °C`
            : `Blank: unzeroed · ${tempC.toFixed(1)} °C`,
      state: setupState,
    },
    {
      label: !sweepRun
        ? "M–M sweep: not run"
        : highAbsAlert
          ? `Sweep: A340 ${maxA340 !== null ? maxA340.toFixed(2) : ">1.95"} AU (CEILING)`
          : elevatedKm
            ? `Sweep: Km ${appKm !== null ? `${appKm.toFixed(1)} µM` : "high"} (ELEVATED Km)`
            : `Sweep: Km ${appKm !== null ? `${appKm.toFixed(1)} µM` : "—"} · Vmax ${appVmax !== null ? appVmax.toFixed(0) : "—"}`,
      state: sweepState,
    },
    {
      label:
        !progressChecked && !enzChecked
          ? "Progress / 1:4 E: not run"
          : progressCurved || enzDepletion
            ? progressChecked
              ? `Progress: ${slopeRatio !== null ? `${(slopeRatio * 100).toFixed(0)}%` : "curved"} tail (DEPLETION)`
              : `1:4 Enzyme: ${enzRecRatio !== null ? `${enzRecRatio.toFixed(2)}×` : ">1.2×"} (DEPLETION)`
            : progressChecked
              ? `Progress: R² ${r2_60 !== null ? r2_60.toFixed(4) : "—"} (linear)`
              : `1:4 Enzyme: ${enzRecRatio !== null ? `${enzRecRatio.toFixed(2)}×` : "1.0×"} (linear)`,
      state: progState,
    },
    {
      label: !beerChecked
        ? "Beer–Lambert: not run"
        : strayLightAlert
          ? `Beer–Lambert: 1cm ${ratio1cm !== null ? `${ratio1cm.toFixed(2)}×` : "<1.85×"} (STRAY LIGHT)`
          : `Beer–Lambert: 1cm ${ratio1cm !== null ? `${ratio1cm.toFixed(2)}×` : "2.0×"} · 0.2cm ${ratio02cm !== null ? `${ratio02cm.toFixed(2)}×` : "2.0×"}`,
      state: beerState,
    },
    {
      label: lbChecked
        ? lbCompetitive
          ? `LB: y-int ${lbYRatio !== null ? `${lbYRatio.toFixed(2)}×` : "1.0×"} · slope ${lbSlopeRatio !== null ? `${lbSlopeRatio.toFixed(2)}×` : ">1.6×"} (COMPETITIVE)`
          : lbShifted
            ? `LB: y-int ${lbYRatio !== null ? `${lbYRatio.toFixed(2)}×` : "shifted"} (SHIFTED)`
            : `LB: y-int ${lbYRatio !== null ? `${lbYRatio.toFixed(2)}×` : "1.0×"} · slope ${lbSlopeRatio !== null ? `${lbSlopeRatio.toFixed(2)}×` : "1.0×"}`
        : lampStandby
          ? "Lamp: standby & cuvette rinsed"
          : "Lineweaver–Burk: not run",
      state: lbState,
    },
  ];

  // Top dark plot: Michaelis-Menten v0([S]) over x=224..424 (w=200), y=44..98 (base=98)
  const mmX0 = 224;
  const mmW = 200;
  const mmBaseY = 98;
  const mmSpanY = 50;
  const refMmPts: string[] = [];
  const obsMmPts: string[] = [];
  const effKm = appKm ?? 15.0;
  const effVmax = appVmax ?? 120.0;
  for (let i = 0; i <= 36; i += 1) {
    const u = i / 36;
    const s = u * 160;
    const x = mmX0 + u * mmW;
    const vRef = (120 * s) / (15 + s);
    refMmPts.push(
      `${x.toFixed(1)},${(mmBaseY - (vRef / 135) * mmSpanY).toFixed(1)}`,
    );
    if (sweepRun) {
      const vObs = (effVmax * s) / (effKm + s);
      obsMmPts.push(
        `${x.toFixed(1)},${(mmBaseY - Math.min(1, vObs / 135) * mmSpanY).toFixed(1)}`,
      );
    }
  }

  // Bottom dark plot: 0-180 s progress curve over x=224..424 (w=200), y=120..168 (base=166)
  const prBaseY = 166;
  const prSpanY = 42;
  const progPts: string[] = [];
  if (progressChecked) {
    for (let i = 0; i <= 36; i += 1) {
      const u = i / 36;
      const x = mmX0 + u * mmW;
      const val = progressCurved ? (1 - Math.exp(-3.4 * u)) * 0.72 : u * 0.92;
      progPts.push(`${x.toFixed(1)},${(prBaseY - val * prSpanY).toFixed(1)}`);
    }
  }

  // Beer-Lambert 2x dilution bar widths (0..2.2x -> 0..84 px, 1.85x tick at 70.6 px)
  const blTrackW = 84;
  const blBarW = (ratio: number | null) =>
    ratio !== null
      ? Math.max(4, Math.min(blTrackW, (ratio / 2.2) * blTrackW))
      : 0;

  const svg = (
    <>
      {/* Left: UV-Vis 340 nm Lamp, Quartz Cuvette, & Detector */}
      <rect
        x="14"
        y="16"
        width="178"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          strayLightAlert || denatured ? "alert" : setupState,
        )}
        strokeWidth="1.6"
      />
      <text
        x="103"
        y="34"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        340 nm UV-Vis Optics
      </text>

      {/* UV Lamp */}
      <rect
        x="22"
        y="48"
        width="40"
        height="30"
        rx="4"
        fill={lampStandby ? "var(--wash)" : "var(--warn-bg)"}
        stroke={lampStandby ? "var(--graph-border)" : "var(--warn-ink)"}
        strokeWidth="1.4"
      />
      <text
        x="42"
        y="62"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill={lampStandby ? "var(--muted)" : "var(--warn-ink)"}
      >
        D2 Lamp
      </text>
      <text x="42" y="73" textAnchor="middle" fontSize="8" fill="var(--muted)">
        {lampStandby ? "OFF" : "340 nm"}
      </text>

      {/* Beam through cuvette to photodiode */}
      <line
        x1="62"
        y1="63"
        x2="142"
        y2="63"
        stroke={lampStandby ? "var(--graph-border)" : "var(--legend-tertiary)"}
        strokeWidth={lampStandby ? "1.3" : "2.2"}
        strokeDasharray={lampStandby ? "3 3" : undefined}
      />

      {/* Stray-light bypass arc ONLY when visibly revealed */}
      {strayLightAlert && (
        <path
          d="M 62 56 Q 103 37 142 56"
          fill="none"
          stroke="var(--legend-secondary)"
          strokeWidth="1.6"
          strokeDasharray="3 2"
        />
      )}

      {/* Quartz Cuvette */}
      <rect
        x="85"
        y="44"
        width="34"
        height="40"
        rx="3"
        fill={strayLightAlert ? "var(--alert-bg)" : "var(--ok-bg)"}
        stroke={
          strayLightAlert
            ? "var(--legend-secondary)"
            : blankZeroed
              ? "var(--pine)"
              : "var(--graph-border)"
        }
        strokeWidth="1.6"
      />
      <text
        x="102"
        y="67"
        textAnchor="middle"
        fontSize="8.2"
        fontWeight="700"
        fill={strayLightAlert ? "var(--alert-ink)" : "var(--graph-text)"}
      >
        1 cm
      </text>

      {/* Photodiode Detector */}
      <rect
        x="142"
        y="48"
        width="40"
        height="30"
        rx="4"
        fill="var(--wash)"
        stroke="var(--graph-axis)"
        strokeWidth="1.4"
      />
      <text
        x="162"
        y="66"
        textAnchor="middle"
        fontSize="8.8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Det
      </text>

      {/* Peltier Cuvette Block */}
      <rect
        x="72"
        y="86"
        width="60"
        height="20"
        rx="3"
        fill={themeFill(denatured ? "alert" : tempEquil ? "ok" : "neutral")}
        stroke={adaptiveThemeStroke(
          denatured ? "alert" : tempEquil ? "ok" : "neutral",
        )}
        strokeWidth="1.3"
      />
      <text
        x="102"
        y="99"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill={themeInk(denatured ? "alert" : tempEquil ? "ok" : "neutral")}
      >
        {tempC.toFixed(1)} °C
      </text>

      {/* Optics telemetry */}
      <text
        x="24"
        y="128"
        fontSize="9.2"
        fontWeight="700"
        fill={blankZeroed ? "var(--ok-ink)" : "var(--muted)"}
      >
        Blank: {blankZeroed ? "340 nm zeroed" : "Not zeroed"}
      </text>
      <text
        x="24"
        y="146"
        fontSize="9.2"
        fontWeight="700"
        fill={
          strayLightAlert
            ? "var(--alert-ink)"
            : sweepRun
              ? "var(--ok-ink)"
              : "var(--muted)"
        }
      >
        Peak A340:{" "}
        {maxA340 !== null
          ? `${maxA340.toFixed(2)} AU${maxA340 >= 1.95 ? "!" : ""}`
          : "—"}
      </text>
      <text x="24" y="164" fontSize="9.2" fill="var(--muted)">
        Km_app: {appKm !== null ? `${appKm.toFixed(1)} µM` : "—"}
      </text>
      <text x="24" y="182" fontSize="9.2" fill="var(--muted)">
        Vmax: {appVmax !== null ? `${appVmax.toFixed(1)} µM/m` : "—"}
      </text>
      <text
        x="24"
        y="196"
        fontSize="8.8"
        fontWeight="600"
        fill={lampStandby ? "var(--ok-ink)" : "var(--muted)"}
      >
        {lampStandby ? "Lamp standby · rinsed" : "Lamp active"}
      </text>

      {/* Center: Console for M-M Sweep & 0-180 s Progress Curve */}
      <rect
        x="200"
        y="16"
        width="244"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          highAbsAlert || denatured || progressCurved
            ? "alert"
            : elevatedKm
              ? "warn"
              : sweepRun
                ? "ok"
                : "neutral",
        )}
        strokeWidth="1.8"
      />
      <text
        x="322"
        y="33"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Michaelis–Menten & Progress Trace
      </text>

      {/* Top mini-plot: Michaelis-Menten v0([S]) */}
      <rect
        x="212"
        y="40"
        width="220"
        height="64"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      <line x1="224" y1="98" x2="424" y2="98" stroke="var(--graph-axis)" />
      <text x="218" y="51" fontSize="7.8" fill="var(--muted)">
        v0
      </text>
      <text x="424" y="51" textAnchor="end" fontSize="7.8" fill="var(--muted)">
        v0([S]) 5–150 µM
      </text>
      <polyline
        points={refMmPts.join(" ")}
        fill="none"
        stroke="var(--graph-border)"
        strokeWidth="1.2"
        strokeDasharray="3 3"
      />
      {sweepRun ? (
        <polyline
          points={obsMmPts.join(" ")}
          fill="none"
          stroke={
            highAbsAlert || denatured
              ? "var(--legend-secondary)"
              : elevatedKm
                ? "var(--warn-ink)"
                : "var(--pine)"
          }
          strokeWidth="2.1"
        />
      ) : (
        <text
          x="322"
          y="76"
          textAnchor="middle"
          fontSize="9"
          fill="var(--muted)"
        >
          Run 5-point substrate sweep
        </text>
      )}

      {/* Bottom mini-plot: 0-180 s Progress Curve */}
      <rect
        x="212"
        y="112"
        width="220"
        height="60"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      <line x1="224" y1="166" x2="424" y2="166" stroke="var(--graph-axis)" />
      <text x="218" y="123" fontSize="7.8" fill="var(--muted)">
        [P]
      </text>
      <text x="424" y="123" textAnchor="end" fontSize="7.8" fill="var(--muted)">
        0–180 s (20 µM)
      </text>
      {progressChecked ? (
        <>
          <line
            x1="224"
            y1="166"
            x2="380"
            y2="124"
            stroke="var(--graph-border)"
            strokeWidth="1.2"
            strokeDasharray="3 3"
          />
          <polyline
            points={progPts.join(" ")}
            fill="none"
            stroke={progressCurved ? "var(--legend-secondary)" : "var(--pine)"}
            strokeWidth="2.1"
          />
          {progressCurved && (
            <text
              x="380"
              y="156"
              textAnchor="middle"
              fontSize="8.5"
              fontWeight="700"
              fill="var(--alert-ink)"
            >
              Curved tail
            </text>
          )}
        </>
      ) : (
        <text
          x="322"
          y="146"
          textAnchor="middle"
          fontSize="9"
          fill="var(--muted)"
        >
          Inspect 0–180 s progress curve
        </text>
      )}

      {/* Console footer */}
      <text
        x="322"
        y="191"
        textAnchor="middle"
        fontSize="9.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {progressChecked
          ? `R²(0–60s) ${r2_60?.toFixed(4) ?? "—"} · tail ${slopeRatio !== null ? `${(slopeRatio * 100).toFixed(0)}%` : "—"}${enzChecked && enzRecRatio !== null ? ` · 1:4E ${enzRecRatio.toFixed(2)}×` : ""}`
          : enzChecked && enzRecRatio !== null
            ? `1:4 Enzyme (0–20s) ratio: ${enzRecRatio.toFixed(2)}×`
            : "Baseline ref: Km ~15 µM · Vmax ~120 µM/min"}
      </text>

      {/* Right Top: Beer-Lambert 1 cm vs 0.2 cm Linearity Bars */}
      <rect
        x="452"
        y="16"
        width="174"
        height="92"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(beerState)}
        strokeWidth="1.6"
      />
      <text
        x="539"
        y="33"
        textAnchor="middle"
        fontSize="9.8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Beer–Lambert 2× Ratio
      </text>
      <text
        x="460"
        y="54"
        fontSize="8.8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        1.0 cm
      </text>
      <rect
        x="496"
        y="44"
        width={blTrackW}
        height="12"
        rx="3"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {beerChecked && ratio1cm !== null && (
        <rect
          x="497"
          y="45"
          width={Math.max(3, blBarW(ratio1cm) - 2)}
          height="10"
          rx="2"
          fill={strayLightAlert ? "var(--legend-secondary)" : "var(--pine)"}
        />
      )}
      <text
        x="620"
        y="54"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(beerState)}
      >
        {ratio1cm !== null ? `${ratio1cm.toFixed(2)}×` : "—"}
      </text>

      <text
        x="460"
        y="75"
        fontSize="8.8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        0.2 cm
      </text>
      <rect
        x="496"
        y="65"
        width={blTrackW}
        height="12"
        rx="3"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {beerChecked && ratio02cm !== null && (
        <rect
          x="497"
          y="66"
          width={Math.max(3, blBarW(ratio02cm) - 2)}
          height="10"
          rx="2"
          fill="var(--pine)"
        />
      )}
      <text
        x="620"
        y="75"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={beerChecked ? "var(--ok-ink)" : "var(--muted)"}
      >
        {ratio02cm !== null ? `${ratio02cm.toFixed(2)}×` : "—"}
      </text>

      {/* 1.85x linearity threshold marker */}
      <line
        x1="567"
        y1="42"
        x2="567"
        y2="80"
        stroke="var(--graph-axis)"
        strokeWidth="1.2"
        strokeDasharray="2 2"
      />
      <text
        x="539"
        y="98"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(beerState)}
      >
        {!beerChecked
          ? "Gate ≥ 1.85× (ideal 2.00×)"
          : strayLightAlert
            ? "STRAY LIGHT: 0.2 cm restored"
            : "Linear Beer–Lambert regime"}
      </text>

      {/* Right Bottom: Lineweaver-Burk Intercept Indicator */}
      <rect
        x="452"
        y="114"
        width="174"
        height="90"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(lbChecked ? lbState : "neutral")}
        strokeWidth="1.6"
      />
      <text
        x="539"
        y="130"
        textAnchor="middle"
        fontSize="9.8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Lineweaver–Burk (1/v vs 1/S)
      </text>

      {/* Mini reciprocal plot axes */}
      <line
        x1="466"
        y1="176"
        x2="612"
        y2="176"
        stroke="var(--graph-border)"
        strokeWidth="1"
      />
      <line
        x1="510"
        y1="136"
        x2="510"
        y2="180"
        stroke="var(--graph-border)"
        strokeWidth="1"
      />
      {/* Reference uninhibited dashed line */}
      <line
        x1="472"
        y1="176"
        x2="604"
        y2="149"
        stroke="var(--graph-border)"
        strokeWidth="1.3"
        strokeDasharray="3 3"
      />
      {lbChecked ? (
        lbCompetitive ? (
          <>
            <line
              x1="492"
              y1="176"
              x2="588"
              y2="136"
              stroke="var(--legend-secondary)"
              strokeWidth="2"
            />
            <circle cx="510" cy="168" r="3" fill="var(--pine)" />
            <text
              x="568"
              y="170"
              textAnchor="middle"
              fontSize="8"
              fontWeight="700"
              fill="var(--alert-ink)"
            >
              Shared 1/Vmax
            </text>
          </>
        ) : lbShifted ? (
          <>
            <line
              x1="476"
              y1="164"
              x2="604"
              y2="138"
              stroke="var(--legend-secondary)"
              strokeWidth="2"
            />
            <circle cx="510" cy="157" r="3" fill="var(--legend-secondary)" />
            <text
              x="568"
              y="170"
              textAnchor="middle"
              fontSize="8"
              fontWeight="700"
              fill="var(--alert-ink)"
            >
              Shifted y-int
            </text>
          </>
        ) : (
          <>
            <line
              x1="472"
              y1="176"
              x2="604"
              y2="149"
              stroke="var(--pine)"
              strokeWidth="2"
            />
            <circle cx="510" cy="168" r="3" fill="var(--pine)" />
          </>
        )
      ) : (
        <text
          x="556"
          y="160"
          textAnchor="middle"
          fontSize="8.5"
          fill="var(--muted)"
        >
          Not compared
        </text>
      )}

      <text
        x="539"
        y="196"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(lbChecked ? lbState : "neutral")}
      >
        {lbChecked
          ? `y-int ${lbYRatio?.toFixed(2) ?? "—"}× · slope ${lbSlopeRatio?.toFixed(2) ?? "—"}×`
          : "Compare 1/Vmax & slope"}
      </text>
    </>
  );

  return {
    heading: "Synthetic UV-Vis 340 nm enzyme kinetics & linearity schematic",
    caption:
      "Synthetic teaching model showing 340 nm blank zeroing, Peltier block temperature, Michaelis–Menten velocity and progress traces, 1 cm vs 0.2 cm Beer–Lambert linearity, and Lineweaver–Burk checks.",
    badges,
    svg,
  };
}
