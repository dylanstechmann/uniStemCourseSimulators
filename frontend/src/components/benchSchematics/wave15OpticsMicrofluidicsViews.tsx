import type { BenchRun } from "../../types";
import {
  adaptiveThemeStroke,
  booleanField,
  latestActionEntry,
  numericField,
  panelMap,
  parseRegexNumber,
  themeFill,
  themeInk,
  themeStroke,
  type BadgeState,
  type SchematicView,
  type StatusBadge,
} from "./shared";

/* 1. Fluorescence Microscope Köhler Alignment, Bleaching & SNR Triage ------ */

export function buildFluorescenceMicroscopeView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic fluorescence microscope bench");
  const safetyRaw =
    bench.get("Optical safety & shutter") ??
    "NOT VERIFIED (enclosure interlock & shutter pending)";
  const koehlerRaw = bench.get("Köhler field diaphragm") ?? "not aligned";
  const oilRaw = bench.get("60×/1.40 NA immersion oil") ?? "not inspected";
  const cubeRaw = bench.get("Filter cube & channels") ?? "not verified";
  const sweepRaw = bench.get("Exposure/gain linearity sweep") ?? "not run";
  const psfRaw = bench.get("100 nm bead PSF FWHM & SNR") ?? "not measured";

  const safetyVerified = safetyRaw.startsWith("VERIFIED");
  const shutterParked = safetyRaw.startsWith("PARKED SAFE");
  const safetyState: BadgeState =
    safetyVerified || shutterParked ? "ok" : "warn";

  const koehlerEntry = latestActionEntry(
    run.log,
    "align_koehler_field_diaphragm",
  );
  const oilEntry = latestActionEntry(
    run.log,
    "inspect_objective_immersion_oil",
  );
  const cubeEntry = latestActionEntry(run.log, "verify_filter_cube_channels");
  const sweepEntry = latestActionEntry(run.log, "run_exposure_gain_sweep");
  const psfEntry = latestActionEntry(run.log, "measure_bead_psf_fwhm");

  const koehlerData = koehlerEntry?.events.find(
    (e) => e.kind === "readout",
  )?.data;
  const oilData = oilEntry?.events.find((e) => e.kind === "readout")?.data;
  const cubeData = cubeEntry?.events.find((e) => e.kind === "readout")?.data;
  const sweepData = sweepEntry?.events.find((e) => e.kind === "readout")?.data;
  const psfData = psfEntry?.events.find((e) => e.kind === "readout")?.data;

  // Latest 32-bin intensity histogram from exposure sweep or bead PSF
  let intensityBins: number[] | null = null;
  for (let i = run.log.length - 1; i >= 0; i -= 1) {
    const ev = run.log[i].events.find((e) => e.kind === "readout");
    const bins = ev?.data?.intensity_bins;
    if (Array.isArray(bins) && bins.length > 0) {
      intensityBins = bins.map((v) => Number(v) || 0);
      break;
    }
  }

  // Köhler alignment state
  const koehlerDone = koehlerRaw !== "not aligned" || koehlerData !== undefined;
  const koehlerCv =
    typeof koehlerData?.uniformity_cv_pct === "number"
      ? koehlerData.uniformity_cv_pct
      : (() => {
          const m = koehlerRaw.match(/field CV\s*(\d+(?:\.\d+)?)%/);
          return m ? Number(m[1]) : null;
        })();
  const koehlerPass =
    typeof koehlerData?.koehler_pass === "boolean"
      ? koehlerData.koehler_pass
      : koehlerRaw.includes("(PASS)");
  const koehlerAlert = koehlerDone && !koehlerPass;
  const koehlerState: BadgeState = !koehlerDone
    ? "neutral"
    : koehlerAlert
      ? "alert"
      : "ok";

  // Immersion oil state
  const oilDone = oilRaw !== "not inspected" || oilData !== undefined;
  const oilBubble =
    typeof oilData?.bubble_present === "boolean"
      ? oilData.bubble_present
      : oilRaw.includes("BUBBLE DETECTED");
  const effNa =
    typeof oilData?.effective_na === "number"
      ? oilData.effective_na
      : (() => {
          const m = oilRaw.match(/eff NA\s*(\d+(?:\.\d+)?)/);
          return m ? Number(m[1]) : null;
        })();
  const oilState: BadgeState = !oilDone
    ? "neutral"
    : oilBubble
      ? "alert"
      : "ok";

  // Filter cube state
  const cubeDone = cubeRaw !== "not verified" || cubeData !== undefined;
  const bleedPct =
    typeof cubeData?.bleedthrough_pct === "number"
      ? cubeData.bleedthrough_pct
      : (() => {
          const m = cubeRaw.match(/crosstalk\s*(\d+(?:\.\d+)?)%/);
          return m ? Number(m[1]) : null;
        })();
  const cubePass =
    typeof cubeData?.cube_pass === "boolean"
      ? cubeData.cube_pass
      : cubeRaw.includes("(PASS)");
  const cubeAlert = cubeDone && !cubePass;
  const cubeState: BadgeState = !cubeDone
    ? "neutral"
    : cubeAlert
      ? "alert"
      : "ok";

  // Exposure/gain linearity & photobleaching state
  const sweepDone = sweepRaw !== "not run" || sweepData !== undefined;
  const peakAdu =
    typeof sweepData?.peak_adu === "number"
      ? sweepData.peak_adu
      : typeof psfData?.bead_peak_adu === "number"
        ? psfData.bead_peak_adu
        : (() => {
            const m = sweepRaw.match(/peak\s*(\d+(?:\.\d+)?)\s*ADU/);
            return m ? Number(m[1]) : null;
          })();
  const clippedPct =
    typeof sweepData?.clipped_pixels_pct === "number"
      ? sweepData.clipped_pixels_pct
      : (() => {
          const m = sweepRaw.match(/clipped\s*(\d+(?:\.\d+)?)%/);
          return m ? Number(m[1]) : null;
        })();
  const linRatio =
    typeof sweepData?.linearity_ratio === "number"
      ? sweepData.linearity_ratio
      : (() => {
          const m = sweepRaw.match(/2× ratio\s*(\d+(?:\.\d+)?)×/);
          return m ? Number(m[1]) : null;
        })();
  const bleachPct =
    typeof sweepData?.bleaching_loss_pct === "number"
      ? sweepData.bleaching_loss_pct
      : (() => {
          const m = sweepRaw.match(/bleach\s*(\d+(?:\.\d+)?)%/);
          return m ? Number(m[1]) : null;
        })();
  const clipAlert =
    typeof sweepData?.clipped_alert === "boolean"
      ? sweepData.clipped_alert
      : sweepRaw.includes("CLIPPED") || Boolean(psfData?.bead_clipped);
  const bleachAlert =
    typeof sweepData?.bleaching_alert === "boolean"
      ? sweepData.bleaching_alert
      : sweepRaw.includes("BLEACH HIGH");
  const sensorState: BadgeState =
    !sweepDone && !psfData
      ? "neutral"
      : clipAlert
        ? "alert"
        : bleachAlert
          ? "warn"
          : "ok";

  // Bead PSF FWHM & SNR state
  const psfDone = psfRaw !== "not measured" || psfData !== undefined;
  const psfFwhm =
    typeof psfData?.psf_fwhm_nm === "number"
      ? psfData.psf_fwhm_nm
      : (() => {
          const m = psfRaw.match(/FWHM\s*(\d+(?:\.\d+)?)\s*nm/);
          return m ? Number(m[1]) : null;
        })();
  const snrVal =
    typeof psfData?.bead_snr === "number"
      ? psfData.bead_snr
      : typeof sweepData?.snr === "number"
        ? sweepData.snr
        : (() => {
            const m = psfRaw.match(/SNR\s*(\d+(?:\.\d+)?)/);
            return m ? Number(m[1]) : null;
          })();
  const psfPass =
    typeof psfData?.psf_pass === "boolean"
      ? psfData.psf_pass
      : psfRaw.includes("(PASS)");
  const psfState: BadgeState = !psfDone ? "neutral" : psfPass ? "ok" : "alert";

  // Histogram geometry (x=26..374, y=118..188)
  const plotX = 26;
  const plotY = 118;
  const plotW = 348;
  const plotH = 70;
  const binCount = intensityBins ? intensityBins.length : 32;
  const maxBin = intensityBins ? Math.max(1, ...intensityBins) : 1;
  const barW = plotW / binCount;

  const beamStroke = !safetyVerified
    ? "var(--graph-border)"
    : clipAlert || cubeAlert || oilBubble || koehlerAlert
      ? "var(--warn-ink)"
      : "var(--pine)";

  const badges: StatusBadge[] = [
    {
      label: safetyVerified
        ? "Shutter: OPEN (Interlock PASS)"
        : shutterParked
          ? "Shutter: PARKED SAFE (0%)"
          : "Shutter: Unverified",
      state: safetyState,
    },
    {
      label: koehlerAlert
        ? `Köhler: MISALIGNED (CV ${koehlerCv !== null ? `${koehlerCv.toFixed(1)}%` : "high"})`
        : oilBubble
          ? `Immersion oil: AIR BUBBLE (NA ${effNa !== null ? effNa.toFixed(2) : "low"})`
          : koehlerDone || oilDone
            ? `Köhler & Oil: PASS${effNa !== null ? ` (NA ${effNa.toFixed(2)})` : ""}`
            : "Köhler & Oil: pending",
      state:
        koehlerAlert || oilBubble
          ? "alert"
          : koehlerDone || oilDone
            ? "ok"
            : "neutral",
    },
    {
      label: cubeAlert
        ? `Filter cube: BLEEDTHROUGH (${bleedPct !== null ? `${bleedPct.toFixed(1)}%` : "high"})`
        : clipAlert
          ? `sCMOS: SATURATION CLIP (${clippedPct !== null ? `${clippedPct.toFixed(1)}%` : "rail"})`
          : bleachAlert
            ? `Photobleaching: HIGH (${bleachPct !== null ? `${bleachPct.toFixed(1)}%` : ">10%"})`
            : cubeDone || sweepDone
              ? `Cube & Sensor: linear${linRatio !== null ? ` (${linRatio.toFixed(2)}×)` : ""}`
              : "Cube & Sensor: pending",
      state:
        cubeAlert || clipAlert
          ? "alert"
          : bleachAlert
            ? "warn"
            : cubeDone || sweepDone
              ? "ok"
              : "neutral",
    },
    {
      label:
        psfDone && psfFwhm !== null
          ? `PSF: ${psfFwhm.toFixed(1)} nm${snrVal !== null ? ` · SNR ${snrVal.toFixed(1)}` : ""} (${psfPass ? "PASS" : "ALERT"})`
          : "PSF & SNR: pending",
      state: psfState,
    },
  ];

  const svg = (
    <>
      <desc>
        {`Fluorescence microscope optical train, 32-bin sCMOS intensity histogram, and PSF/SNR schematic. ${badges.map((b) => b.label).join(". ")}.`}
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

      {/* Top optical train strip */}
      <rect
        x="14"
        y="10"
        width="612"
        height="82"
        rx="6"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1.4"
      />
      <text
        x="24"
        y="25"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Epifluorescence Optical Train (488 nm ex → 525 nm em)
      </text>
      <text
        x="616"
        y="25"
        textAnchor="end"
        fontSize="9"
        fontWeight="700"
        fill={themeInk(safetyState)}
      >
        {safetyVerified
          ? "ENCLOSURE CLOSED · SHUTTER OPEN"
          : shutterParked
            ? "SHUTTER PARKED SAFE (0%)"
            : "SAFETY INTERLOCK UNVERIFIED"}
      </text>

      {/* Connecting optical axis beam */}
      <line
        x1="88"
        y1="57"
        x2="516"
        y2="57"
        stroke={beamStroke}
        strokeWidth="2.2"
        strokeDasharray={safetyVerified ? undefined : "4 3"}
      />

      {/* Stage 1: Illumination source */}
      <rect
        x="22"
        y="34"
        width="74"
        height="48"
        rx="5"
        fill={themeFill(safetyState)}
        stroke={themeStroke(safetyState)}
        strokeWidth="1.4"
      />
      <text
        x="59"
        y="49"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Illumination
      </text>
      <circle
        cx="41"
        cy="66"
        r="4.5"
        fill={
          safetyVerified
            ? "var(--pine)"
            : shutterParked
              ? "var(--legend-tertiary)"
              : "var(--warn-ink)"
        }
      />
      <text
        x="50"
        y="69"
        fontSize="8.5"
        fontWeight="600"
        fill={themeInk(safetyState)}
      >
        {safetyVerified ? "488 LED" : shutterParked ? "0% OFF" : "LOCK"}
      </text>

      {/* Stage 2: Köhler condenser */}
      <rect
        x="114"
        y="34"
        width="82"
        height="48"
        rx="5"
        fill={themeFill(koehlerState)}
        stroke={themeStroke(koehlerState)}
        strokeWidth="1.4"
      />
      <text
        x="155"
        y="49"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Condenser
      </text>
      <text
        x="155"
        y="63"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight={koehlerAlert ? "700" : "400"}
        fill={themeInk(koehlerState)}
      >
        {!koehlerDone
          ? "Köhler: —"
          : koehlerAlert
            ? "MISALIGNED"
            : `CV ${koehlerCv !== null ? `${koehlerCv.toFixed(1)}%` : "OK"}`}
      </text>
      <text x="155" y="75" textAnchor="middle" fontSize="8" fill="var(--muted)">
        Field iris
      </text>

      {/* Stage 3: Sample slide */}
      <rect
        x="214"
        y="34"
        width="74"
        height="48"
        rx="5"
        fill={bleachAlert ? "var(--warn-bg)" : "var(--wash)"}
        stroke={bleachAlert ? "var(--warn-ink)" : "var(--graph-border)"}
        strokeWidth="1.4"
      />
      <text
        x="251"
        y="49"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Sample
      </text>
      <line
        x1="226"
        y1="61"
        x2="276"
        y2="61"
        stroke="var(--graph-axis)"
        strokeWidth="2"
      />
      <circle
        cx="251"
        cy="61"
        r="3.2"
        fill={bleachAlert ? "var(--warn-ink)" : "var(--pine)"}
      />
      <text
        x="251"
        y="75"
        textAnchor="middle"
        fontSize="8"
        fontWeight={bleachAlert ? "700" : "400"}
        fill={bleachAlert ? "var(--warn-ink)" : "var(--muted)"}
      >
        {bleachAlert ? "BLEACH!" : "100 nm bead"}
      </text>

      {/* Stage 4: 60x Objective & Immersion Oil */}
      <rect
        x="306"
        y="34"
        width="88"
        height="48"
        rx="5"
        fill={themeFill(oilState)}
        stroke={themeStroke(oilState)}
        strokeWidth="1.4"
      />
      <text
        x="350"
        y="49"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        60× Objective
      </text>
      {oilBubble && (
        <circle
          cx="322"
          cy="64"
          r="5"
          fill="var(--paper)"
          stroke="var(--legend-secondary)"
          strokeWidth="1.5"
        />
      )}
      <text
        x={oilBubble ? "356" : "350"}
        y="64"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight={oilBubble ? "700" : "400"}
        fill={themeInk(oilState)}
      >
        {!oilDone ? "Oil: —" : oilBubble ? "BUBBLE!" : "Oil PASS"}
      </text>
      <text x="350" y="76" textAnchor="middle" fontSize="8" fill="var(--muted)">
        {effNa !== null ? `NA ${effNa.toFixed(2)}` : "1.40 NA"}
      </text>

      {/* Stage 5: Dichroic Filter Cube */}
      <rect
        x="412"
        y="34"
        width="86"
        height="48"
        rx="5"
        fill={themeFill(cubeState)}
        stroke={themeStroke(cubeState)}
        strokeWidth="1.4"
      />
      <line
        x1="422"
        y1="74"
        x2="444"
        y2="48"
        stroke={
          cubeAlert ? "var(--legend-secondary)" : "var(--legend-tertiary)"
        }
        strokeWidth="1.6"
        strokeDasharray="3 2"
      />
      <text
        x="455"
        y="48"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Dichroic Cube
      </text>
      <text
        x="466"
        y="64"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight={cubeAlert ? "700" : "400"}
        fill={themeInk(cubeState)}
      >
        {!cubeDone ? "Cube: —" : cubeAlert ? "BLEED!" : "Isolated"}
      </text>
      <text x="466" y="76" textAnchor="middle" fontSize="8" fill="var(--muted)">
        {bleedPct !== null ? `${bleedPct.toFixed(1)}% xt` : "GFP/RFP"}
      </text>

      {/* Stage 6: sCMOS Sensor */}
      <rect
        x="516"
        y="34"
        width="100"
        height="48"
        rx="5"
        fill={themeFill(sensorState)}
        stroke={themeStroke(sensorState)}
        strokeWidth="1.4"
      />
      <text
        x="566"
        y="49"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        sCMOS Sensor
      </text>
      <text
        x="566"
        y="64"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight={clipAlert ? "700" : "600"}
        fill={themeInk(sensorState)}
      >
        {!sweepDone && !psfDone
          ? "16-bit standby"
          : clipAlert
            ? "CLIPPED RAIL!"
            : peakAdu !== null
              ? `${peakAdu.toFixed(0)} ADU`
              : "Linear"}
      </text>
      <text x="566" y="76" textAnchor="middle" fontSize="8" fill="var(--muted)">
        {linRatio !== null ? `2× lin: ${linRatio.toFixed(2)}×` : "65,535 max"}
      </text>

      {/* Bottom left card: Live 32-Bin Intensity Histogram */}
      <rect
        x="14"
        y="98"
        width="374"
        height="112"
        rx="6"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1.4"
      />
      <text
        x="26"
        y="112"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        32-Bin sCMOS Intensity Histogram
      </text>
      <text
        x="376"
        y="112"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="600"
        fill={clipAlert ? "var(--alert-ink)" : "var(--muted)"}
      >
        {clippedPct !== null
          ? `Clipped: ${clippedPct.toFixed(2)}%${clipAlert ? " (SATURATED)" : ""}`
          : "0–65,535 ADU"}
      </text>

      {/* Histogram plot region */}
      <rect
        x={plotX}
        y={plotY}
        width={plotW}
        height={plotH}
        fill="var(--graph-bg)"
        stroke="var(--graph-grid)"
        strokeWidth="1"
      />
      {[0.25, 0.5, 0.75].map((frac) => (
        <line
          key={frac}
          x1={plotX + plotW * frac}
          y1={plotY}
          x2={plotX + plotW * frac}
          y2={plotY + plotH}
          stroke="var(--graph-grid)"
          strokeDasharray="3 3"
        />
      ))}
      {/* 16-bit saturation ceiling marker */}
      <line
        x1={plotX + plotW - 2}
        y1={plotY}
        x2={plotX + plotW - 2}
        y2={plotY + plotH}
        stroke="var(--legend-secondary)"
        strokeWidth="1.3"
        strokeDasharray="2 2"
      />

      {intensityBins ? (
        intensityBins.map((val, idx) => {
          const hPx = Math.max(
            2,
            (Math.sqrt(val) / Math.sqrt(maxBin)) * (plotH - 6),
          );
          const x = plotX + idx * barW + 1;
          const y = plotY + plotH - hPx;
          const isTopClip = idx === intensityBins.length - 1 && clipAlert;
          const isLeakPedestal = cubeAlert && idx >= 5 && idx <= 13;
          const fill = isTopClip
            ? "var(--legend-secondary)"
            : isLeakPedestal
              ? "var(--warn-ink)"
              : "var(--pine)";
          return (
            <rect
              key={idx}
              x={x.toFixed(1)}
              y={y.toFixed(1)}
              width={Math.max(2, barW - 2).toFixed(1)}
              height={hPx.toFixed(1)}
              fill={fill}
              opacity="0.88"
            />
          );
        })
      ) : (
        <>
          <line
            x1={plotX + 6}
            y1={plotY + plotH - 6}
            x2={plotX + plotW - 6}
            y2={plotY + plotH - 6}
            stroke="var(--graph-border)"
            strokeWidth="1.2"
            strokeDasharray="5 4"
          />
          <text
            x={plotX + plotW / 2}
            y={plotY + plotH / 2 + 4}
            textAnchor="middle"
            fontSize="9"
            fill="var(--muted)"
          >
            Run exposure sweep or bead PSF to populate 32-bin histogram
          </text>
        </>
      )}

      {/* X-axis baseline & ticks */}
      <line
        x1={plotX}
        y1={plotY + plotH}
        x2={plotX + plotW}
        y2={plotY + plotH}
        stroke="var(--graph-axis)"
        strokeWidth="1.2"
      />
      {[
        { label: "0", frac: 0, anchor: "start" as const },
        { label: "16k", frac: 0.25, anchor: "middle" as const },
        { label: "32k", frac: 0.5, anchor: "middle" as const },
        { label: "48k", frac: 0.75, anchor: "middle" as const },
        { label: "65.5k ADU", frac: 1, anchor: "end" as const },
      ].map((t) => (
        <text
          key={t.label}
          x={plotX + plotW * t.frac}
          y="201"
          textAnchor={t.anchor}
          fontSize="8.5"
          fill="var(--muted)"
        >
          {t.label}
        </text>
      ))}

      {/* Bottom right card: PSF FWHM & Rose SNR Badges */}
      <rect
        x="398"
        y="98"
        width="228"
        height="112"
        rx="6"
        fill={themeFill(psfState)}
        stroke={themeStroke(psfState)}
        strokeWidth="1.5"
      />
      <text
        x="410"
        y="114"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Bead PSF FWHM &amp; Rose SNR
      </text>

      {/* Inset PSF badge */}
      <rect
        x="410"
        y="122"
        width="98"
        height="44"
        rx="5"
        fill="var(--paper)"
        stroke={themeStroke(psfState)}
        strokeWidth="1.3"
      />
      <text
        x="459"
        y="138"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill={themeInk(psfState)}
      >
        {psfFwhm !== null ? `${psfFwhm.toFixed(1)} nm` : "PSF —"}
      </text>
      <text
        x="459"
        y="154"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="600"
        fill="var(--muted)"
      >
        {!psfDone
          ? "Limit ≤ 260 nm"
          : psfFwhm !== null && psfFwhm > 260
            ? "BROADENED"
            : "FWHM OK"}
      </text>

      {/* Inset SNR badge */}
      <rect
        x="516"
        y="122"
        width="98"
        height="44"
        rx="5"
        fill="var(--paper)"
        stroke={
          snrVal === null
            ? "var(--graph-border)"
            : snrVal < 12
              ? "var(--legend-secondary)"
              : "var(--pine)"
        }
        strokeWidth="1.3"
      />
      <text
        x="565"
        y="138"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill={
          snrVal === null
            ? "var(--muted)"
            : snrVal < 12
              ? "var(--alert-ink)"
              : "var(--ok-ink)"
        }
      >
        {snrVal !== null ? `SNR ${snrVal.toFixed(1)}` : "SNR —"}
      </text>
      <text
        x="565"
        y="154"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="600"
        fill="var(--muted)"
      >
        {snrVal === null ? "Target ≥ 12.0" : snrVal < 12 ? "LOW SNR" : "SNR OK"}
      </text>

      {/* Bottom diagnostics footer inside right card */}
      <text x="410" y="182" fontSize="8.5" fill="var(--graph-text)">
        {bleachPct !== null
          ? `10-frame bleach: ${bleachPct.toFixed(1)}% (cap ≤ 10%)`
          : "Photobleaching: pending sweep"}
      </text>
      <text x="410" y="198" fontSize="8.5" fill="var(--muted)">
        {koehlerAlert
          ? "Active cue: Köhler field shading"
          : oilBubble
            ? "Active cue: Immersion-oil bubble"
            : cubeAlert
              ? "Active cue: Filter-cube bleedthrough"
              : clipAlert
                ? "Active cue: 16-bit sCMOS clipping"
                : "Run optical checks to isolate fault"}
      </text>
    </>
  );

  return {
    heading:
      "Synthetic fluorescence microscope optical train, histogram & PSF schematic",
    caption:
      "Displays optical train alignment (illumination, Köhler condenser, sample, 60× oil objective, dichroic cube, sCMOS sensor), live 32-bin intensity histogram, and PSF FWHM / Rose SNR telemetry derived strictly from visible bench state.",
    badges,
    svg,
  };
}

/* 2. Microfluidic Flow-Focusing Chip Priming, Bubble Purge & Droplet CV ---- */

export function buildMicrofluidicDropletView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic microfluidic droplet bench");
  const boundaryRaw =
    bench.get("Chip & fluidic boundary") ??
    "NOT INSPECTED (bond, waste catch & zero check pending)";
  const bpRaw = bench.get("Outlet back-pressure") ?? "not stabilized";
  const flowRaw = bench.get("Flow-ratio & Ca sweep") ?? "not swept";
  const purgeRaw = bench.get("Inline bubble-trap purge") ?? "not purged";
  const dropletRaw = bench.get("Droplet diameter & CV%") ?? "not inspected";

  const boundaryVerified = boundaryRaw.startsWith("VERIFIED");
  const pumpsParked = boundaryRaw.startsWith("DEPRESSURIZED");
  const boundaryState: BadgeState =
    boundaryVerified || pumpsParked ? "ok" : "warn";

  const bpEntry = latestActionEntry(run.log, "stabilize_outlet_backpressure");
  const flowEntry = latestActionEntry(run.log, "sweep_flow_ratio_capillary");
  const purgeEntry = latestActionEntry(run.log, "purge_inline_bubble_trap");
  const dropletEntry = latestActionEntry(run.log, "inspect_droplet_cv");

  const bpData = bpEntry?.events.find((e) => e.kind === "readout")?.data;
  const flowData = flowEntry?.events.find((e) => e.kind === "readout")?.data;
  const purgeData = purgeEntry?.events.find((e) => e.kind === "readout")?.data;
  const dropletData = dropletEntry?.events.find(
    (e) => e.kind === "readout",
  )?.data;

  // Pressure drop (kPa) & ripple (kPa p-p)
  const deltaPKpa =
    typeof dropletData?.delta_p_kpa === "number"
      ? dropletData.delta_p_kpa
      : typeof purgeData?.dp_after_kpa === "number"
        ? purgeData.dp_after_kpa
        : typeof flowData?.delta_p_kpa === "number"
          ? flowData.delta_p_kpa
          : typeof bpData?.inlet_dp_kpa === "number"
            ? bpData.inlet_dp_kpa
            : (() => {
                const m =
                  flowRaw.match(/ΔP\s*(\d+(?:\.\d+)?)\s*kPa/) ??
                  bpRaw.match(/inlet ΔP\s*(\d+(?:\.\d+)?)\s*kPa/);
                return m ? Number(m[1]) : null;
              })();

  const rippleKpa =
    typeof dropletData?.ripple_kpa === "number"
      ? dropletData.ripple_kpa
      : typeof purgeData?.ripple_after_kpa === "number"
        ? purgeData.ripple_after_kpa
        : typeof flowData?.ripple_kpa === "number"
          ? flowData.ripple_kpa
          : typeof bpData?.ripple_kpa === "number"
            ? bpData.ripple_kpa
            : (() => {
                const m = bpRaw.match(/ripple\s*(\d+(?:\.\d+)?)\s*kPa/);
                return m ? Number(m[1]) : null;
              })();

  const rippleHz =
    typeof dropletData?.ripple_hz === "number"
      ? dropletData.ripple_hz
      : typeof flowData?.ripple_hz === "number"
        ? flowData.ripple_hz
        : typeof bpData?.ripple_hz === "number"
          ? bpData.ripple_hz
          : 0;

  const overpressureAlert =
    (deltaPKpa !== null && deltaPKpa > 65) ||
    Boolean(bpData?.overpressure_alert) ||
    Boolean(flowData?.overpressure_alert) ||
    bpRaw.includes("OCCLUSION");
  const pulsationAlert =
    !overpressureAlert &&
    rippleKpa !== null &&
    rippleKpa > 2.0 &&
    rippleHz > 0.1;

  // Bubble purge state
  const purgeDone = purgeRaw !== "not purged" || purgeData !== undefined;
  const purgedGasNl =
    typeof purgeData?.purged_gas_nl === "number"
      ? purgeData.purged_gas_nl
      : (() => {
          const m = purgeRaw.match(/(\d+(?:\.\d+)?)\s*nL/);
          return m ? Number(m[1]) : null;
        })();
  const bubblePurged = purgedGasNl !== null && purgedGasNl > 1.0;
  const bubbleActive =
    !bubblePurged &&
    !overpressureAlert &&
    !pulsationAlert &&
    rippleKpa !== null &&
    rippleKpa > 2.0;

  // Capillary number & wall contact angle
  const caVal =
    typeof flowData?.capillary_number === "number"
      ? flowData.capillary_number
      : (() => {
          const m = flowRaw.match(/Ca\s*(\d+(?:\.\d+)?)/);
          return m ? Number(m[1]) : null;
        })();
  const contactAngle =
    typeof flowData?.contact_angle_deg === "number"
      ? flowData.contact_angle_deg
      : typeof dropletData?.contact_angle_deg === "number"
        ? dropletData.contact_angle_deg
        : (() => {
            const m = flowRaw.match(/θ_wall\s*(\d+(?:\.\d+)?)°/);
            return m ? Number(m[1]) : null;
          })();
  const wettingAlert =
    (contactAngle !== null && contactAngle < 95) ||
    Boolean(flowData?.wetting_alert);

  // Droplet CV% & train
  const dropletDone =
    dropletRaw !== "not inspected" || dropletData !== undefined;
  const dropletCv =
    typeof dropletData?.droplet_cv_pct === "number"
      ? dropletData.droplet_cv_pct
      : (() => {
          const m = dropletRaw.match(/CV\s*(\d+(?:\.\d+)?)%/);
          return m ? Number(m[1]) : null;
        })();
  const meanDiameter =
    typeof dropletData?.mean_diameter_um === "number"
      ? dropletData.mean_diameter_um
      : (() => {
          const m = dropletRaw.match(/mean\s*(\d+(?:\.\d+)?)\s*µm/);
          return m ? Number(m[1]) : null;
        })();
  const sphericity =
    typeof dropletData?.sphericity === "number"
      ? dropletData.sphericity
      : (() => {
          const m = dropletRaw.match(/sphericity\s*(\d+(?:\.\d+)?)/);
          return m ? Number(m[1]) : null;
        })();
  const genHz =
    typeof dropletData?.generation_hz === "number"
      ? dropletData.generation_hz
      : null;
  const cvPass =
    typeof dropletData?.cv_pass === "boolean"
      ? dropletData.cv_pass
      : dropletRaw.includes("MONODISPERSE PASS");
  const trainDiameters: number[] | null = Array.isArray(
    dropletData?.droplet_diameters_um,
  )
    ? dropletData.droplet_diameters_um.map((v: unknown) => Number(v) || 50)
    : null;

  const pressureState: BadgeState =
    deltaPKpa === null
      ? "neutral"
      : overpressureAlert || pulsationAlert
        ? "alert"
        : bubbleActive
          ? "warn"
          : "ok";
  const surfaceState: BadgeState = wettingAlert
    ? "alert"
    : bubblePurged
      ? "warn"
      : bubbleActive
        ? "warn"
        : purgeDone || contactAngle !== null
          ? "ok"
          : "neutral";
  const cvState: BadgeState = !dropletDone
    ? "neutral"
    : cvPass
      ? "ok"
      : "alert";

  // Pressure-drop bar gauge scale (0..120 kPa across 290 px)
  const dpBarX = 26;
  const dpBarW = 290;
  const dpMax = 120;
  const dpFillW =
    deltaPKpa !== null
      ? (Math.min(dpMax, Math.max(0, deltaPKpa)) / dpMax) * dpBarW
      : 0;
  const dpCapX = dpBarX + (65 / dpMax) * dpBarW;

  const badges: StatusBadge[] = [
    {
      label: pumpsParked
        ? "Manifold: PARKED SAFE (0 kPa)"
        : boundaryVerified
          ? "Boundary: VERIFIED"
          : "Boundary: Uninspected",
      state: boundaryState,
    },
    {
      label:
        deltaPKpa !== null
          ? overpressureAlert
            ? `ΔP: ${deltaPKpa.toFixed(1)} kPa (OCCLUSION)`
            : pulsationAlert
              ? `Ripple: ${rippleKpa?.toFixed(2) ?? "high"} kPa (PULSATION)`
              : `ΔP: ${deltaPKpa.toFixed(1)} kPa${rippleKpa !== null ? ` · Ripple ${rippleKpa.toFixed(2)} kPa` : ""}`
          : "Pressure ΔP: pending",
      state: pressureState,
    },
    {
      label: wettingAlert
        ? `Wetting: INVERTED (${contactAngle !== null ? `${contactAngle.toFixed(0)}°` : "<95°"})`
        : bubblePurged
          ? `Bubble trap: PURGED ${purgedGasNl?.toFixed(1)} nL`
          : bubbleActive
            ? "Bubble trap: gas spikes active"
            : purgeDone
              ? "Bubble trap: 0.0 nL clear"
              : "Wetting & Purge: pending",
      state: surfaceState,
    },
    {
      label:
        dropletDone && dropletCv !== null
          ? `Droplet CV: ${dropletCv.toFixed(1)}% (${cvPass ? "PASS" : "ALERT"})`
          : "Droplet CV: pending",
      state: cvState,
    },
  ];

  const svg = (
    <>
      <desc>
        {`Microfluidic flow-focusing cross-junction, droplet train, pressure-drop gauge, and droplet CV schematic. ${badges.map((b) => b.label).join(". ")}.`}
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

      {/* Top card: Flow-Focusing Cross-Junction & Live Droplet Train */}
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
        y="25"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        50 × 50 µm Flow-Focusing Cross-Junction &amp; Live Droplet Train
      </text>
      <text
        x="616"
        y="25"
        textAnchor="end"
        fontSize="9"
        fontWeight="600"
        fill="var(--muted)"
      >
        {caVal !== null
          ? `Ca = ${caVal.toFixed(4)}${contactAngle !== null ? ` · Wall θ ${contactAngle.toFixed(0)}°` : ""}`
          : "Standby — inspect boundary, prime & sweep Ca"}
      </text>

      {/* Channel fluid fills */}
      {/* Continuous oil vertical cross arms */}
      <rect
        x="120"
        y="32"
        width="20"
        height="72"
        fill="var(--avail-bg)"
        stroke="var(--graph-axis)"
        strokeWidth="1.3"
      />
      {/* Dispersed aqueous left inlet */}
      <rect
        x="24"
        y="58"
        width="98"
        height="20"
        fill="var(--pine-soft)"
        stroke="var(--graph-axis)"
        strokeWidth="1.3"
      />
      {/* Orifice throat */}
      <rect
        x="138"
        y="61"
        width="26"
        height="14"
        fill={overpressureAlert ? "var(--alert-bg)" : "var(--avail-bg)"}
        stroke={
          overpressureAlert ? "var(--legend-secondary)" : "var(--graph-axis)"
        }
        strokeWidth="1.4"
      />
      {/* Downstream droplet viewing channel */}
      <rect
        x="164"
        y="50"
        width="448"
        height="36"
        rx="4"
        fill="var(--avail-bg)"
        stroke={wettingAlert ? "var(--legend-secondary)" : "var(--graph-axis)"}
        strokeWidth={wettingAlert ? "2" : "1.4"}
      />

      {/* Inlet flow labels */}
      <text x="30" y="71" fontSize="8.5" fontWeight="700" fill="var(--pine)">
        Aq Qd
      </text>
      <text
        x="104"
        y="43"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill="var(--legend-tertiary)"
      >
        Oil Qc ↓
      </text>
      <text
        x="104"
        y="99"
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill="var(--legend-tertiary)"
      >
        Oil Qc ↑
      </text>

      {/* Visible upstream trapped gas bubble cue */}
      {bubbleActive && (
        <>
          <ellipse
            cx="84"
            cy="68"
            rx="14"
            ry="6"
            fill="var(--warn-bg)"
            stroke="var(--warn-ink)"
            strokeWidth="1.6"
          />
          <text
            x="84"
            y="47"
            textAnchor="middle"
            fontSize="8"
            fontWeight="700"
            fill="var(--warn-ink)"
          >
            Gas slug!
          </text>
        </>
      )}

      {/* Visible purged bubble badge */}
      {bubblePurged && (
        <text
          x="74"
          y="48"
          textAnchor="middle"
          fontSize="8"
          fontWeight="700"
          fill="var(--ok-ink)"
        >
          Purged {purgedGasNl?.toFixed(1)} nL
        </text>
      )}

      {/* Visible particulate debris wedge inside orifice */}
      {overpressureAlert && (
        <>
          <polygon
            points="144,62 156,66 151,74 142,72"
            fill="var(--legend-secondary)"
          />
          <text
            x="151"
            y="45"
            textAnchor="middle"
            fontSize="8"
            fontWeight="700"
            fill="var(--alert-ink)"
          >
            Debris!
          </text>
        </>
      )}

      {/* Visible wetting wall-pinning label */}
      {wettingAlert && (
        <text
          x="388"
          y="45"
          textAnchor="middle"
          fontSize="8.5"
          fontWeight="700"
          fill="var(--alert-ink)"
        >
          Wall-pinned aqueous slugs (θ &lt; 95° — hydrophobic coating lost)
        </text>
      )}

      {/* Visible compliance pulsation envelope */}
      {pulsationAlert && (
        <path
          d="M 176 54 Q 230 46 284 54 T 392 54 T 500 54 T 602 54"
          fill="none"
          stroke="var(--warn-ink)"
          strokeWidth="1.2"
          strokeDasharray="3 2"
        />
      )}

      {/* Live droplet train in downstream channel */}
      {trainDiameters ? (
        trainDiameters.map((dUm, idx) => {
          const cx = 186 + idx * 36.5;
          const baseR = Math.max(4.5, Math.min(13.5, (dUm / 52) * 9.5));
          const rx = wettingAlert ? Math.min(16, baseR * 1.38) : baseR;
          const ry = wettingAlert ? Math.min(14.5, baseR * 0.92) : baseR;
          const cy = wettingAlert ? (idx % 2 === 0 ? 64 : 71) : 68;
          const fill = cvPass
            ? "var(--pine)"
            : wettingAlert || overpressureAlert
              ? "var(--legend-secondary)"
              : "var(--warn-ink)";
          return (
            <ellipse
              key={idx}
              cx={cx.toFixed(1)}
              cy={cy}
              rx={rx.toFixed(1)}
              ry={ry.toFixed(1)}
              fill={fill}
              stroke="var(--graph-bg)"
              strokeWidth="1.1"
              opacity="0.9"
            />
          );
        })
      ) : caVal !== null ? (
        Array.from({ length: 10 }, (_, idx) => (
          <circle
            key={idx}
            cx={192 + idx * 42}
            cy={68}
            r={8.5}
            fill="var(--pine-soft)"
            stroke="var(--pine)"
            strokeWidth="1.3"
            strokeDasharray="2 2"
          />
        ))
      ) : (
        <>
          <line
            x1="176"
            y1="68"
            x2="600"
            y2="68"
            stroke="var(--graph-border)"
            strokeWidth="1.2"
            strokeDasharray="5 4"
          />
          <text
            x="388"
            y="71"
            textAnchor="middle"
            fontSize="9"
            fill="var(--muted)"
          >
            Sweep Qc/Qd flow ratio &amp; inspect droplet CV% to render train
          </text>
        </>
      )}

      {/* Bottom left card: Pressure-Drop Bar Gauge (ΔP kPa) */}
      <rect
        x="14"
        y="120"
        width="318"
        height="88"
        rx="6"
        fill={themeFill(pressureState)}
        stroke={themeStroke(pressureState)}
        strokeWidth="1.5"
      />
      <text
        x="26"
        y="136"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Pressure-Drop Gauge (ΔP kPa) &amp; Ripple
      </text>
      <rect
        x={dpBarX}
        y="144"
        width={dpBarW}
        height="14"
        rx="3"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1"
      />
      {deltaPKpa !== null && (
        <rect
          x={dpBarX}
          y="145"
          width={Math.max(3, dpFillW)}
          height="12"
          rx="2"
          fill={
            overpressureAlert
              ? "var(--legend-secondary)"
              : pulsationAlert || bubbleActive
                ? "var(--warn-ink)"
                : "var(--pine)"
          }
        />
      )}
      {/* 65 kPa PDMS bond limit marker */}
      <line
        x1={dpCapX}
        y1="141"
        x2={dpCapX}
        y2="162"
        stroke="var(--warn-ink)"
        strokeWidth="1.4"
        strokeDasharray="2 2"
      />
      <text
        x={dpCapX + 4}
        y="170"
        fontSize="8.5"
        fontWeight="600"
        fill="var(--warn-ink)"
      >
        65 kPa bond cap
      </text>
      <text x="316" y="170" textAnchor="end" fontSize="8.5" fill="var(--muted)">
        120 kPa
      </text>
      <text
        x="26"
        y="186"
        fontSize="9"
        fontWeight="700"
        fill={themeInk(pressureState)}
      >
        {deltaPKpa !== null
          ? `ΔP ${deltaPKpa.toFixed(1)} kPa · Ripple ${rippleKpa !== null ? `${rippleKpa.toFixed(2)} kPa` : "—"}${rippleHz > 0.1 ? ` (${rippleHz.toFixed(2)} Hz)` : ""}`
          : "ΔP & ripple: pending back-pressure check"}
      </text>
      <text x="26" y="200" fontSize="8.5" fill="var(--muted)">
        {purgeDone
          ? bubblePurged
            ? `Bubble trap vented ${purgedGasNl?.toFixed(1)} nL air slug`
            : "Bubble trap vented 0.0 nL (no trapped air)"
          : "Inline bubble trap: not purged"}
      </text>

      {/* Bottom right card: Droplet CV% Badge & Stabilization Status */}
      <rect
        x="342"
        y="120"
        width="284"
        height="88"
        rx="6"
        fill={themeFill(cvState)}
        stroke={themeStroke(cvState)}
        strokeWidth="1.5"
      />
      <text
        x="354"
        y="136"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Droplet Monodispersity &amp; Sign-Off
      </text>
      <text x="354" y="155" fontSize="9" fill="var(--graph-text)">
        {meanDiameter !== null
          ? `Mean d: ${meanDiameter.toFixed(1)} µm${genHz !== null ? ` · ${genHz.toFixed(0)} Hz` : ""}`
          : "Diameter: pending inspection"}
      </text>
      <text x="354" y="172" fontSize="9" fill="var(--graph-text)">
        {sphericity !== null
          ? `Sphericity: ${sphericity.toFixed(2)} (min ≥ 0.90)`
          : "Sphericity: pending inspection"}
      </text>
      <text
        x="354"
        y="194"
        fontSize="8.5"
        fontWeight="600"
        fill={themeInk(boundaryState)}
      >
        {pumpsParked
          ? "Pumps parked safe (0 µL/min, 0 kPa)"
          : boundaryVerified
            ? "Manifold pressurized (depressurize at end)"
            : "Boundary inspection pending"}
      </text>

      {/* Inset Droplet CV% badge */}
      <rect
        x="516"
        y="130"
        width="100"
        height="68"
        rx="5"
        fill="var(--paper)"
        stroke={themeStroke(cvState)}
        strokeWidth="1.5"
      />
      <text
        x="566"
        y="148"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill="var(--muted)"
      >
        Droplet CV%
      </text>
      <text
        x="566"
        y="170"
        textAnchor="middle"
        fontSize="14"
        fontWeight="700"
        fill={themeInk(cvState)}
      >
        {dropletCv !== null ? `${dropletCv.toFixed(1)}%` : "—"}
      </text>
      <text
        x="566"
        y="188"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(cvState)}
      >
        {!dropletDone ? "PENDING" : cvPass ? "PASS (≤ 3.5%)" : "ALERT (> 3.5%)"}
      </text>
    </>
  );

  return {
    heading:
      "Synthetic microfluidic flow-focusing junction, ΔP gauge & droplet CV schematic",
    caption:
      "Displays the 50 × 50 µm flow-focusing cross-junction, live 12-droplet imaging train, ΔP kPa pressure-drop bar gauge against the 65 kPa PDMS cap, droplet CV% badge, and visible bubble/wetting/debris telemetry cues.",
    badges,
    svg,
  };
}

/* 3. AFM Nanoindentation & Cell-Traction Mechanobiology Triage -------------- */

export function buildAfmMechanobiologyView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic AFM & cell-traction bench");
  const thermalRow =
    bench.get("Optical lever & thermal tune") ?? "not aligned / not tuned";
  const glassRow =
    bench.get("Hard-glass InvOLS check") ?? "unverified (preset 42.0 nm/V)";
  const baselineRow = bench.get("Baseline Hertz indentation") ?? "not measured";
  const tfmRow = bench.get("Cell traction (TFM beads)") ?? "not measured";
  const recalRow = bench.get("Glass InvOLS recalibration") ?? "not run";
  const depthRow = bench.get("Depth probe (200 vs 1200 nm)") ?? "not run";
  const hystRow = bench.get("Retract hysteresis & BSA") ?? "not run";
  const piezoRow =
    bench.get("Z-piezo head & SLD laser") ?? "idle (head staged above dish)";

  const thermalEvent = latestActionEntry(
    run.log,
    "align_laser_and_thermal_tune",
  )?.events.find((e) => e.kind === "readout");
  const glassEvent = latestActionEntry(
    run.log,
    "verify_invols_on_glass",
  )?.events.find((e) => e.kind === "readout");
  const baselineEvent = latestActionEntry(
    run.log,
    "measure_cell_gel_indentation",
  )?.events.find((e) => e.kind === "readout");
  const tfmEvent = latestActionEntry(
    run.log,
    "measure_cell_traction_tfm",
  )?.events.find((e) => e.kind === "readout");
  const recalEvent = latestActionEntry(
    run.log,
    "recalibrate_invols_on_glass",
  )?.events.find((e) => e.kind === "readout");
  const depthEvent = latestActionEntry(
    run.log,
    "run_depth_dependence_probe",
  )?.events.find((e) => e.kind === "readout");
  const hystEvent = latestActionEntry(
    run.log,
    "inspect_retract_hysteresis_and_bsa_passivation",
  )?.events.find((e) => e.kind === "readout");
  const parkEvent = latestActionEntry(
    run.log,
    "retract_and_park_piezo_head",
  )?.events.find((e) => e.kind === "info");

  const thermalTuned =
    thermalRow !== "not aligned / not tuned" || Boolean(thermalEvent);
  const glassVerified =
    !glassRow.startsWith("unverified") || Boolean(glassEvent);
  const recalRun = recalRow !== "not run" || Boolean(recalEvent);
  const recalCorrected =
    recalRun &&
    (booleanField(recalEvent?.data, "invols_miscalibration_corrected") ===
      true ||
      recalRow.includes("(recovered)"));

  const kcApp =
    numericField(recalEvent?.data, "calibrated_kc_n_m") ??
    numericField(thermalEvent?.data, "apparent_kc_n_m") ??
    parseRegexNumber(thermalRow, /k_c\s+(\d+(?:\.\d+)?)/);
  const kcOffSpec =
    !recalCorrected &&
    thermalTuned &&
    (booleanField(thermalEvent?.data, "kc_in_spec") === false ||
      thermalRow.includes("off spec"));

  const measuredGlassInvols =
    numericField(recalEvent?.data, "calibrated_invols_nm_v") ??
    numericField(glassEvent?.data, "measured_glass_invols_nm_v") ??
    parseRegexNumber(glassRow, /(\d+(?:\.\d+)?)\s*nm\/V/);
  const glassRatio =
    numericField(recalEvent?.data, "correction_ratio") ??
    numericField(glassEvent?.data, "invols_ratio") ??
    parseRegexNumber(glassRow, /\((\d+(?:\.\d+)?)×/);
  const glassMismatch =
    !recalCorrected &&
    glassVerified &&
    (booleanField(glassEvent?.data, "invols_matched") === false ||
      glassRow.includes("mismatch"));

  const baselineMeasured =
    baselineRow !== "not measured" || Boolean(baselineEvent);
  const eApp =
    numericField(baselineEvent?.data, "apparent_modulus_kpa") ??
    parseRegexNumber(baselineRow, /E_app\s+(\d+(?:\.\d+)?)/);
  const depthNm =
    numericField(baselineEvent?.data, "indentation_nm") ??
    parseRegexNumber(baselineRow, /at\s+(\d+(?:\.\d+)?)\s*nm/);
  const hertzR2 =
    numericField(baselineEvent?.data, "hertz_r2") ??
    parseRegexNumber(baselineRow, /R²\s+(\d+(?:\.\d+)?)/);
  const excessiveDepth =
    baselineMeasured &&
    (booleanField(baselineEvent?.data, "excessive_depth") === true ||
      (depthNm !== null && depthNm > 1000));
  const depthInBand =
    baselineMeasured &&
    (booleanField(baselineEvent?.data, "depth_in_band") ??
      (depthNm !== null ? depthNm >= 400 && depthNm <= 800 : true));
  const eElevated = baselineMeasured && eApp !== null && eApp > 4.2 * 1.25;
  const r2Poor = baselineMeasured && hertzR2 !== null && hertzR2 < 0.94;

  const tfmMeasured = tfmRow !== "not measured" || Boolean(tfmEvent);
  const tRms =
    numericField(tfmEvent?.data, "rms_traction_pa") ??
    parseRegexNumber(tfmRow, /T_rms\s+(\d+(?:\.\d+)?)/);
  const uRms =
    numericField(tfmEvent?.data, "rms_bead_disp_um") ??
    parseRegexNumber(tfmRow, /u_rms\s+(\d+(?:\.\d+)?)/);
  const beadsClamped =
    tfmMeasured &&
    (booleanField(tfmEvent?.data, "beads_clamped") === true ||
      tfmRow.includes("clamped"));
  const tractionElevated =
    tfmMeasured &&
    !beadsClamped &&
    (booleanField(tfmEvent?.data, "traction_elevated") === true ||
      tfmRow.includes("inflated"));

  const recalVerifE =
    numericField(recalEvent?.data, "verification_e_app_kpa") ??
    parseRegexNumber(recalRow, /E_app\s+(\d+(?:\.\d+)?)/);

  const depthProbeRun = depthRow !== "not run" || Boolean(depthEvent);
  const e200 =
    numericField(depthEvent?.data, "e_app_200_kpa") ??
    parseRegexNumber(depthRow, /E200\s+(\d+(?:\.\d+)?)/);
  const e1200 =
    numericField(depthEvent?.data, "e_app_1200_kpa") ??
    parseRegexNumber(depthRow, /E1200\s+(\d+(?:\.\d+)?)/);
  const stiffRatio =
    numericField(depthEvent?.data, "stiffening_ratio") ??
    parseRegexNumber(depthRow, /\((\d+(?:\.\d+)?)×/);
  const gelThicknessUm =
    numericField(depthEvent?.data, "measured_gel_thickness_um") ??
    parseRegexNumber(depthRow, /h\s+(\d+(?:\.\d+)?)\s*µm/);
  const deltaOverH =
    numericField(depthEvent?.data, "delta_over_h_1200") ??
    parseRegexNumber(depthRow, /δ\/h\s+(\d+(?:\.\d+)?)/);
  const bottomingDetected =
    depthProbeRun &&
    (booleanField(depthEvent?.data, "bottoming_detected") === true ||
      (stiffRatio !== null &&
        stiffRatio >= 1.25 &&
        deltaOverH !== null &&
        deltaOverH > 0.15));

  const hystRun = hystRow !== "not run" || Boolean(hystEvent);
  const prePulloff =
    numericField(hystEvent?.data, "pre_bsa_pulloff_nn") ??
    parseRegexNumber(hystRow, /pull-off\s+(-?\d+(?:\.\d+)?)/);
  const preHyst =
    numericField(hystEvent?.data, "pre_bsa_hysteresis_pct") ??
    parseRegexNumber(hystRow, /hyst\s+(\d+(?:\.\d+)?)%/);
  const postBsaE =
    numericField(hystEvent?.data, "post_bsa_e_app_kpa") ??
    parseRegexNumber(hystRow, /BSA E_app\s+(\d+(?:\.\d+)?)/);
  const adhesionCleared =
    hystRun &&
    (booleanField(hystEvent?.data, "adhesion_cleared") === true ||
      hystRow.includes("(cleared)"));
  const adhesionFlagged =
    hystRun &&
    (booleanField(hystEvent?.data, "adhesion_flagged") === true ||
      adhesionCleared ||
      (prePulloff !== null && Math.abs(prePulloff) >= 0.5) ||
      (preHyst !== null && preHyst >= 18));

  const piezoParked =
    booleanField(parkEvent?.data, "piezo_parked") === true ||
    piezoRow.startsWith("parked");
  const piezoActive =
    !piezoParked &&
    (piezoRow.startsWith("active") ||
      thermalTuned ||
      glassVerified ||
      baselineMeasured ||
      tfmMeasured ||
      recalRun ||
      depthProbeRun ||
      hystRun);

  const leverState: BadgeState =
    kcOffSpec || glassMismatch
      ? "alert"
      : thermalTuned && glassVerified
        ? "ok"
        : thermalTuned || glassVerified
          ? "warn"
          : "neutral";
  const hertzState: BadgeState = !baselineMeasured
    ? "neutral"
    : excessiveDepth || r2Poor || eElevated
      ? "alert"
      : !depthInBand
        ? "warn"
        : "ok";
  const tfmState: BadgeState = !tfmMeasured
    ? "neutral"
    : beadsClamped || tractionElevated
      ? "alert"
      : "ok";
  const probesDone =
    (recalRun ? 1 : 0) + (depthProbeRun ? 1 : 0) + (hystRun ? 1 : 0);
  const probeState: BadgeState =
    probesDone === 0
      ? "neutral"
      : recalCorrected || bottomingDetected || adhesionFlagged
        ? "alert"
        : "ok";
  const piezoState: BadgeState = piezoParked
    ? "ok"
    : piezoActive
      ? "warn"
      : "neutral";

  const badges: StatusBadge[] = [
    {
      label:
        kcOffSpec || glassMismatch
          ? `Lever/InvOLS: k_c ${kcApp !== null ? `${kcApp.toFixed(3)} N/m` : "off-spec"} · ${measuredGlassInvols !== null ? `${measuredGlassInvols.toFixed(1)} nm/V` : "mismatch"} (MISMATCH)`
          : recalCorrected
            ? `Lever/InvOLS: ${measuredGlassInvols !== null ? `${measuredGlassInvols.toFixed(1)} nm/V` : "recal"} · k_c ${kcApp !== null ? `${kcApp.toFixed(3)} N/m` : "0.045"} (RECAL OK)`
            : thermalTuned && glassVerified
              ? `Lever/InvOLS: k_c ${kcApp !== null ? `${kcApp.toFixed(3)} N/m` : "0.045"} · ${measuredGlassInvols !== null ? `${measuredGlassInvols.toFixed(1)} nm/V` : "42.0 nm/V"}`
              : thermalTuned
                ? `Lever: k_c ${kcApp !== null ? `${kcApp.toFixed(3)} N/m` : "tuned"} · Glass pending`
                : "Lever/InvOLS: not aligned",
      state: leverState,
    },
    {
      label: !baselineMeasured
        ? "Hertz E_app: not measured"
        : excessiveDepth
          ? `Hertz: E_app ${eApp !== null ? `${eApp.toFixed(2)} kPa` : "—"} @ ${depthNm !== null ? `${depthNm.toFixed(0)} nm` : ">1000 nm"} (OVER-DEPTH)`
          : eElevated || r2Poor
            ? `Hertz: E_app ${eApp !== null ? `${eApp.toFixed(2)} kPa` : "high"} · R² ${hertzR2 !== null ? hertzR2.toFixed(3) : "—"} (${r2Poor ? "NON-HERTZIAN" : "ELEVATED"})`
            : `Hertz: E_app ${eApp !== null ? `${eApp.toFixed(2)} kPa` : "4.2"} @ ${depthNm !== null ? `${depthNm.toFixed(0)} nm` : "600 nm"} · R² ${hertzR2 !== null ? hertzR2.toFixed(3) : "—"}`,
      state: hertzState,
    },
    {
      label: !tfmMeasured
        ? "TFM beads: not measured"
        : beadsClamped
          ? `TFM: u_rms ${uRms !== null ? `${uRms.toFixed(2)} µm` : "<0.35"} · T_rms ${tRms !== null ? `${tRms.toFixed(0)} Pa` : "—"} (CLAMPED)`
          : tractionElevated
            ? `TFM: T_rms ${tRms !== null ? `${tRms.toFixed(0)} Pa` : "high"} · u_rms ${uRms !== null ? `${uRms.toFixed(2)} µm` : "0.50"} (INFLATED)`
            : `TFM: T_rms ${tRms !== null ? `${tRms.toFixed(0)} Pa` : "340 Pa"} · u_rms ${uRms !== null ? `${uRms.toFixed(2)} µm` : "0.50 µm"}`,
      state: tfmState,
    },
    {
      label:
        probesDone === 0
          ? "Probes: recal / depth / BSA pending"
          : bottomingDetected
            ? `Depth 200→1200: ${stiffRatio !== null ? `${stiffRatio.toFixed(2)}×` : ">1.25×"} · δ/h ${deltaOverH !== null ? deltaOverH.toFixed(2) : ">0.15"} (BOTTOMING)`
            : adhesionFlagged
              ? `BSA probe: pull-off ${prePulloff !== null ? `${prePulloff.toFixed(2)} nN` : "<-0.5"} · hyst ${preHyst !== null ? `${preHyst.toFixed(0)}%` : ">18%"} (${adhesionCleared ? "JKR CLEARED" : "ADHESION"})`
              : recalCorrected
                ? `InvOLS recal: ${glassRatio !== null ? `${glassRatio.toFixed(2)}×` : "1.8×"} → E_app ${recalVerifE !== null ? `${recalVerifE.toFixed(2)} kPa` : "4.2"} (RECOVERED)`
                : `Probes (${probesDone}/3): calibrated & invariant`,
      state: probeState,
    },
    {
      label: piezoParked
        ? "Z-Piezo: parked (+120 µm, SLD standby)"
        : piezoActive
          ? "Z-Piezo: engaged (SLD active)"
          : "Z-Piezo: idle (staged)",
      state: piezoState,
    },
  ];

  // Center top plot: Hertz Force vs Indentation F(δ) on x=228..434 (0..1200 nm), y=46..98 (F=0 at y=92)
  const fx0 = 228;
  const fw = 206;
  const fyZero = 92;
  const fScale = 44 / 10; // up to ~10 nN
  const refHertzPts: string[] = [];
  const measHertzPts: string[] = [];
  const retractPts: string[] = [];
  const effE = eApp ?? 4.2;

  for (let i = 0; i <= 40; i += 1) {
    const u = i / 40;
    const x = fx0 + u * fw;
    // Nominal 4.2 kPa spherical Hertz (R=2.5 um, nu=0.48): F(1200nm) ~ 4.8 nN
    const fNom = 4.8 * Math.pow(u, 1.5);
    refHertzPts.push(`${x.toFixed(1)},${(fyZero - fNom * fScale).toFixed(1)}`);

    if (baselineMeasured) {
      const stiffScale = bottomingDetected ? 1 + 0.55 * u : 1;
      const fMeas = Math.min(
        10.2,
        4.8 * (effE / 4.2) * Math.pow(u, 1.5) * stiffScale,
      );
      measHertzPts.push(
        `${x.toFixed(1)},${(fyZero - fMeas * fScale).toFixed(1)}`,
      );
      if (adhesionFlagged) {
        // Show adhesive pull-off dip below F=0 near shallow contact
        const dip = -1.7 * Math.exp(-Math.pow((u - 0.14) / 0.08, 2));
        const fRet = Math.max(-2.1, fMeas * 0.72 + dip);
        retractPts.push(
          `${x.toFixed(1)},${(fyZero - fRet * fScale).toFixed(1)}`,
        );
      }
    }
  }

  // Baseline marker dot on Hertz curve
  const markerU =
    depthNm !== null ? Math.max(0.05, Math.min(1, depthNm / 1200)) : 0.5;
  const markerX = fx0 + markerU * fw;
  const markerF = Math.min(
    10.2,
    4.8 *
      (effE / 4.2) *
      Math.pow(markerU, 1.5) *
      (bottomingDetected ? 1 + 0.55 * markerU : 1),
  );
  const markerY = fyZero - markerF * fScale;

  // Depth-probe bar scaling (0..10 kPa -> 0..112 px)
  const barW = (val: number | null) =>
    val !== null ? Math.max(6, Math.min(112, (val / 10) * 112)) : 0;

  // TFM displacement bar (0..0.80 um -> 0..136 px, 0.35 um at 59.5 px)
  const uBarW =
    uRms !== null ? Math.max(4, Math.min(136, (uRms / 0.8) * 136)) : 0;

  // Left rig geometry: Z-piezo moves up when parked; gel thinner visually only when bottomingDetected
  const headShiftY = piezoParked ? -8 : 0;
  const gelHeight = bottomingDetected ? 8 : 20;
  const gelY = 122 - gelHeight;

  const svg = (
    <>
      {/* Left: AFM Optical Lever, Cantilever & Cell/Hydrogel Dish */}
      <rect
        x="14"
        y="16"
        width="178"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          leverState === "alert" ? "alert" : piezoState,
        )}
        strokeWidth="1.6"
      />
      <text
        x="103"
        y="33"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        AFM Optical Lever & Dish
      </text>

      {/* SLD Laser & QPD */}
      <rect
        x="22"
        y="42"
        width="36"
        height="18"
        rx="3"
        fill={piezoActive ? "var(--alert-bg)" : "var(--wash)"}
        stroke={piezoActive ? "var(--legend-secondary)" : "var(--graph-border)"}
        strokeWidth="1.2"
      />
      <text
        x="40"
        y="54"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill={piezoActive ? "var(--alert-ink)" : "var(--muted)"}
      >
        SLD
      </text>

      <rect
        x="146"
        y="42"
        width="38"
        height="18"
        rx="3"
        fill={themeFill(leverState)}
        stroke={adaptiveThemeStroke(leverState)}
        strokeWidth="1.2"
      />
      <text
        x="165"
        y="54"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(leverState)}
      >
        QPD
      </text>

      {/* Z-piezo block + cantilever */}
      <rect
        x="76"
        y={42 + headShiftY}
        width="54"
        height="18"
        rx="3"
        fill={themeFill(piezoState)}
        stroke={adaptiveThemeStroke(piezoState)}
        strokeWidth="1.3"
      />
      <text
        x="103"
        y={54 + headShiftY}
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(piezoState)}
      >
        {piezoParked ? "Z +120µm" : "Z-Piezo"}
      </text>

      {/* Optical lever laser rays */}
      <line
        x1="58"
        y1="56"
        x2="108"
        y2={84 + headShiftY}
        stroke={piezoActive ? "var(--legend-secondary)" : "var(--graph-border)"}
        strokeWidth={piezoActive ? "1.6" : "1.1"}
        strokeDasharray={piezoActive ? undefined : "3 3"}
      />
      <line
        x1="108"
        y1={84 + headShiftY}
        x2="146"
        y2="56"
        stroke={
          leverState === "alert" || piezoActive
            ? "var(--legend-secondary)"
            : "var(--graph-border)"
        }
        strokeWidth={piezoActive ? "1.6" : "1.1"}
        strokeDasharray={
          leverState === "alert" ? "4 2" : piezoActive ? undefined : "3 3"
        }
      />

      {/* Cantilever beam + colloidal sphere bead */}
      <line
        x1="82"
        y1={60 + headShiftY}
        x2="82"
        y2={82 + headShiftY}
        stroke="var(--graph-axis)"
        strokeWidth="2.2"
      />
      <line
        x1="82"
        y1={82 + headShiftY}
        x2="118"
        y2={85 + headShiftY}
        stroke="var(--graph-axis)"
        strokeWidth="2.4"
      />
      <circle
        cx="114"
        cy={91 + headShiftY}
        r="5.5"
        fill={adhesionFlagged ? "var(--alert-bg)" : "var(--ok-bg)"}
        stroke={adhesionFlagged ? "var(--legend-secondary)" : "var(--pine)"}
        strokeWidth="1.4"
      />

      {/* Adherent Cell + PAA Hydrogel + Rigid Coverslip */}
      <path
        d={`M72,${gelY} Q114,${gelY - 12} 150,${gelY}`}
        fill="var(--warn-bg)"
        stroke="var(--warn-ink)"
        strokeWidth="1.3"
      />
      <rect
        x="30"
        y={gelY}
        width="146"
        height={gelHeight}
        rx="2"
        fill={bottomingDetected ? "var(--alert-bg)" : "var(--ok-bg)"}
        stroke={bottomingDetected ? "var(--legend-secondary)" : "var(--pine)"}
        strokeWidth="1.3"
      />
      {/* Fiducial TFM beads in gel */}
      <circle cx="52" cy={gelY + gelHeight / 2} r="1.8" fill="var(--pine)" />
      <circle cx="88" cy={gelY + gelHeight / 2} r="1.8" fill="var(--pine)" />
      <circle cx="122" cy={gelY + gelHeight / 2} r="1.8" fill="var(--pine)" />
      <circle cx="154" cy={gelY + gelHeight / 2} r="1.8" fill="var(--pine)" />
      {/* Rigid glass coverslip */}
      <rect
        x="24"
        y="122"
        width="158"
        height="9"
        rx="2"
        fill="var(--wash)"
        stroke="var(--graph-axis)"
        strokeWidth="1.1"
      />
      <text
        x="103"
        y="129.5"
        textAnchor="middle"
        fontSize="7.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {bottomingDetected
          ? `Rigid Glass (thin h≈${gelThicknessUm?.toFixed(1) ?? "3.5"} µm)`
          : "Bare Glass Coverslip"}
      </text>

      {/* Left telemetry summary */}
      <text
        x="24"
        y="148"
        fontSize="9"
        fontWeight="700"
        fill={kcOffSpec ? "var(--alert-ink)" : "var(--graph-text)"}
      >
        k_c:{" "}
        {kcApp !== null
          ? `${kcApp.toFixed(3)} N/m${kcOffSpec ? " (OFF SPEC)" : ""}`
          : "not tuned"}
      </text>
      <text
        x="24"
        y="163"
        fontSize="9"
        fontWeight="700"
        fill={
          glassMismatch
            ? "var(--alert-ink)"
            : glassVerified
              ? "var(--ok-ink)"
              : "var(--muted)"
        }
      >
        InvOLS:{" "}
        {measuredGlassInvols !== null
          ? `${measuredGlassInvols.toFixed(1)} nm/V${glassMismatch ? " (MISMATCH)" : ""}`
          : "preset 42.0 nm/V"}
      </text>
      <text x="24" y="178" fontSize="9" fill="var(--muted)">
        Bath: 37.0 °C · R = 2.5 µm · ν = 0.48
      </text>
      <text
        x="24"
        y="193"
        fontSize="9"
        fontWeight="700"
        fill={themeInk(piezoState)}
      >
        Head:{" "}
        {piezoParked
          ? "PARKED (+120 µm)"
          : piezoActive
            ? "ENGAGED (SLD ON)"
            : "IDLE"}
      </text>

      {/* Center: Console for Hertz F(δ) & 200 vs 1200 nm Depth Probe */}
      <rect
        x="200"
        y="16"
        width="254"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(hertzState)}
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
        Hertz F(δ) & Depth-Probe Console
      </text>

      {/* Top plot: Force-Indentation F(δ) */}
      <rect
        x="212"
        y="40"
        width="230"
        height="68"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      <line x1="228" y1="92" x2="434" y2="92" stroke="var(--graph-axis)" />
      <text x="216" y="51" fontSize="7.5" fill="var(--muted)">
        F
      </text>
      <text x="216" y="95" fontSize="7.5" fill="var(--muted)">
        0
      </text>
      <text x="432" y="51" textAnchor="end" fontSize="7.8" fill="var(--muted)">
        Nominal 4.2 kPa (dashed)
      </text>
      {/* Nominal dashed Hertz reference */}
      <polyline
        points={refHertzPts.join(" ")}
        fill="none"
        stroke="var(--graph-border)"
        strokeWidth="1.3"
        strokeDasharray="3 3"
      />
      {baselineMeasured ? (
        <>
          <polyline
            points={measHertzPts.join(" ")}
            fill="none"
            stroke={
              hertzState === "alert"
                ? "var(--legend-secondary)"
                : hertzState === "warn"
                  ? "var(--warn-ink)"
                  : "var(--pine)"
            }
            strokeWidth="2.1"
          />
          {adhesionFlagged && retractPts.length > 0 && (
            <polyline
              points={retractPts.join(" ")}
              fill="none"
              stroke="var(--legend-secondary)"
              strokeWidth="1.5"
              strokeDasharray="4 2"
            />
          )}
          <circle
            cx={markerX.toFixed(1)}
            cy={markerY.toFixed(1)}
            r="3.2"
            fill="var(--paper)"
            stroke="var(--graph-axis)"
            strokeWidth="1.2"
          />
          <text
            x="232"
            y="62"
            fontSize="8.2"
            fontWeight="700"
            fill={hertzState === "alert" ? "var(--alert-ink)" : "var(--ok-ink)"}
          >
            {`E_app=${eApp?.toFixed(2) ?? "—"} kPa · R²=${hertzR2?.toFixed(3) ?? "—"}`}
          </text>
        </>
      ) : (
        <text
          x="327"
          y="75"
          textAnchor="middle"
          fontSize="9.2"
          fill="var(--muted)"
        >
          Acquire baseline indentation (400–800 nm)
        </text>
      )}
      <text x="228" y="105" fontSize="7.2" fill="var(--muted)">
        0 nm
      </text>
      <text
        x="331"
        y="105"
        textAnchor="middle"
        fontSize="7.2"
        fill="var(--muted)"
      >
        600 nm
      </text>
      <text x="434" y="105" textAnchor="end" fontSize="7.2" fill="var(--muted)">
        1200 nm
      </text>

      {/* Bottom plot: 200 nm vs 1200 nm Depth Probe Bars */}
      <rect
        x="212"
        y="114"
        width="230"
        height="58"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      <text
        x="220"
        y="125"
        fontSize="8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Depth Probe (200 vs 1200 nm)
      </text>
      <text x="434" y="125" textAnchor="end" fontSize="8" fill="var(--muted)">
        {depthProbeRun
          ? `E1200/E200 = ${stiffRatio?.toFixed(2) ?? "—"}×`
          : "Pending"}
      </text>
      {/* 4.2 kPa dashed vertical reference line */}
      <line
        x1={(266 + (4.2 / 10) * 112).toFixed(1)}
        y1="130"
        x2={(266 + (4.2 / 10) * 112).toFixed(1)}
        y2="167"
        stroke="var(--graph-axis)"
        strokeDasharray="2 2"
      />
      <text x="220" y="142" fontSize="8" fill="var(--muted)">
        200 nm
      </text>
      <rect
        x="266"
        y="133"
        width="112"
        height="11"
        rx="2"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {depthProbeRun && e200 !== null && (
        <rect
          x="267"
          y="134"
          width={Math.max(4, barW(e200) - 2)}
          height="9"
          rx="1.5"
          fill="var(--legend-tertiary)"
        />
      )}
      <text
        x="434"
        y="142"
        textAnchor="end"
        fontSize="8"
        fill="var(--graph-text)"
      >
        {e200 !== null ? `${e200.toFixed(2)} kPa` : "—"}
      </text>

      <text x="220" y="160" fontSize="8" fill="var(--muted)">
        1200 nm
      </text>
      <rect
        x="266"
        y="151"
        width="112"
        height="11"
        rx="2"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {depthProbeRun && e1200 !== null && (
        <rect
          x="267"
          y="152"
          width={Math.max(4, barW(e1200) - 2)}
          height="9"
          rx="1.5"
          fill={bottomingDetected ? "var(--legend-secondary)" : "var(--pine)"}
        />
      )}
      <text
        x="434"
        y="160"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={bottomingDetected ? "var(--alert-ink)" : "var(--graph-text)"}
      >
        {e1200 !== null ? `${e1200.toFixed(2)} kPa` : "—"}
      </text>

      {/* Console footer readout */}
      <text
        x="327"
        y="190"
        textAnchor="middle"
        fontSize="9.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {baselineMeasured
          ? `E_app ${eApp?.toFixed(2) ?? "—"} kPa · InvOLS ${measuredGlassInvols?.toFixed(1) ?? "42.0"} · k_c ${kcApp?.toFixed(3) ?? "—"}`
          : "Nominal: E_app ~4.2 kPa · InvOLS 42 nm/V · k_c 0.045"}
      </text>

      {/* Right: TFM Traction & Retract Hysteresis / BSA Indicators */}
      <rect
        x="462"
        y="16"
        width="164"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          tfmState === "alert" || probeState === "alert" ? "alert" : tfmState,
        )}
        strokeWidth="1.6"
      />
      <text
        x="544"
        y="33"
        textAnchor="middle"
        fontSize="10.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        TFM Traction & BSA / Probes
      </text>

      {/* TFM u_rms bar gauge */}
      <text
        x="474"
        y="49"
        fontSize="8.8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        TFM u_rms
      </text>
      <text
        x="614"
        y="49"
        textAnchor="end"
        fontSize="8.8"
        fontWeight="700"
        fill={themeInk(tfmState)}
      >
        {uRms !== null ? `${uRms.toFixed(2)} µm` : "—"}
      </text>
      <rect
        x="474"
        y="54"
        width="136"
        height="11"
        rx="3"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {uBarW > 0 && (
        <rect
          x="475"
          y="55"
          width={Math.max(3, uBarW - 2)}
          height="9"
          rx="2"
          fill={adaptiveThemeStroke(tfmState)}
        />
      )}
      {/* 0.35 µm clamp line */}
      <line
        x1="533.5"
        y1="52"
        x2="533.5"
        y2="67"
        stroke="var(--legend-secondary)"
        strokeWidth="1.2"
        strokeDasharray="2 2"
      />
      <text
        x="533.5"
        y="76"
        textAnchor="middle"
        fontSize="7.4"
        fill="var(--muted)"
      >
        0.35 clamp
      </text>
      <text
        x="474"
        y="90"
        fontSize="8.8"
        fontWeight="700"
        fill={themeInk(tfmState)}
      >
        T_rms:{" "}
        {tRms !== null
          ? `${tRms.toFixed(0)} Pa${beadsClamped ? " (CLAMP)" : tractionElevated ? " (HIGH)" : ""}`
          : "not measured"}
      </text>

      {/* 3 Orthogonal Probe Cards */}
      <rect
        x="472"
        y="98"
        width="144"
        height="29"
        rx="4"
        fill={themeFill(
          recalRun ? (recalCorrected ? "alert" : "ok") : "neutral",
        )}
        stroke={adaptiveThemeStroke(
          recalRun ? (recalCorrected ? "alert" : "ok") : "neutral",
        )}
        strokeWidth="1.2"
      />
      <text
        x="479"
        y="110"
        fontSize="8.3"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        InvOLS Recalibration
      </text>
      <text
        x="479"
        y="122"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(
          recalRun ? (recalCorrected ? "alert" : "ok") : "neutral",
        )}
      >
        {!recalRun
          ? "Pending"
          : recalCorrected
            ? `RECOVERED → ${recalVerifE?.toFixed(2) ?? "4.2"} kPa`
            : `Unchanged (${recalVerifE?.toFixed(2) ?? "—"} kPa)`}
      </text>

      <rect
        x="472"
        y="132"
        width="144"
        height="29"
        rx="4"
        fill={themeFill(
          depthProbeRun ? (bottomingDetected ? "alert" : "ok") : "neutral",
        )}
        stroke={adaptiveThemeStroke(
          depthProbeRun ? (bottomingDetected ? "alert" : "ok") : "neutral",
        )}
        strokeWidth="1.2"
      />
      <text
        x="479"
        y="144"
        fontSize="8.3"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Depth & Gel Height
      </text>
      <text
        x="479"
        y="156"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(
          depthProbeRun ? (bottomingDetected ? "alert" : "ok") : "neutral",
        )}
      >
        {!depthProbeRun
          ? "Pending"
          : bottomingDetected
            ? `BOTTOMING · δ/h ${deltaOverH?.toFixed(2) ?? ">0.15"}`
            : `Invariant · h≈${gelThicknessUm?.toFixed(0) ?? "40"} µm`}
      </text>

      <rect
        x="472"
        y="166"
        width="144"
        height="29"
        rx="4"
        fill={themeFill(
          hystRun ? (adhesionFlagged ? "alert" : "ok") : "neutral",
        )}
        stroke={adaptiveThemeStroke(
          hystRun ? (adhesionFlagged ? "alert" : "ok") : "neutral",
        )}
        strokeWidth="1.2"
      />
      <text
        x="479"
        y="178"
        fontSize="8.3"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Retract Hyst & 1% BSA
      </text>
      <text
        x="479"
        y="190"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(
          hystRun ? (adhesionFlagged ? "alert" : "ok") : "neutral",
        )}
      >
        {!hystRun
          ? "Pending"
          : adhesionCleared
            ? `JKR CLEARED → ${postBsaE?.toFixed(2) ?? "4.2"} kPa`
            : adhesionFlagged
              ? `ADHESION (${prePulloff?.toFixed(2) ?? "—"} nN)`
              : `Low adh (${preHyst?.toFixed(1) ?? "5"}%)`}
      </text>
    </>
  );

  return {
    heading: "Synthetic AFM nanoindentation & cell-traction schematic",
    caption:
      "Derived from visible bench state: SLD optical lever, hard-glass InvOLS, spherical Hertz F(δ), 200 vs 1200 nm depth-dependence, TFM traction displacement, and retract hysteresis/BSA passivation.",
    badges,
    svg,
  };
}
