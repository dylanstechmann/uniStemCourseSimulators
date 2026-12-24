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
        stroke={bleachAlert ? "var(--warn-border)" : "var(--graph-border)"}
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
          stroke="var(--red)"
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
        stroke={cubeAlert ? "var(--red)" : "var(--legend-tertiary)"}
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
        stroke="var(--red)"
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
            ? "var(--red)"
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
              ? "var(--red)"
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
        stroke={overpressureAlert ? "var(--red)" : "var(--graph-axis)"}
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
        stroke={wettingAlert ? "var(--red)" : "var(--graph-axis)"}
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
          <polygon points="144,62 156,66 151,74 142,72" fill="var(--red)" />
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
              ? "var(--red)"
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
              ? "var(--red)"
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
