import type { BenchRun } from "../../types";
import {
  adaptiveThemeStroke,
  latestActionEntry,
  panelMap,
  panelRows,
  parseFirstNumber,
  themeFill,
  themeInk,
  truncate,
  type BadgeState,
  type SchematicView,
  type StatusBadge,
} from "./shared";

function computeWaterZFactor(celsius: number): number {
  const a1 = -3.983035;
  const a2 = 301.797;
  const a3 = 522528.9;
  const a4 = 69.34881;
  const a5 = 999.97495;
  const rho =
    (a5 *
      (1 -
        ((celsius + a1) * (celsius + a1) * (celsius + a2)) /
          (a3 * (celsius + a4)))) /
    1000;
  const airDensity = 0.0012;
  const weightDensity = 8.0;
  return (1 / (rho - airDensity)) * (1 - airDensity / weightDensity);
}

const SUPERSCRIPTS = ["⁰", "¹", "²", "³", "⁴", "⁵", "⁶", "⁷"];

/* 1. Class II Biological Safety Cabinet Session with Spill ------------------ */

export function buildBscSpillView(run: BenchRun): SchematicView {
  const cabinet = panelMap(run, "Cabinet");
  const certRaw = cabinet.get("Certification label");
  const certMonths = parseFirstNumber(certRaw);
  const certExpired = certMonths !== null && certMonths > 12;

  const blowerRaw = cabinet.get("Blower") ?? "off";
  const blowerOn = blowerRaw.toLowerCase().startsWith("on");
  const blowerMinutes = blowerOn ? parseFirstNumber(blowerRaw) : null;
  const blowerPurged = blowerOn && blowerMinutes !== null && blowerMinutes >= 5;
  const blowerState: BadgeState = !blowerOn
    ? "neutral"
    : blowerPurged
      ? "ok"
      : "warn";

  const sashRaw = cabinet.get("Sash") ?? "closed";
  const sashLower = sashRaw.toLowerCase();
  const isSashCertified =
    sashLower === "certified" || sashLower.includes("working");
  const isSashRaised = sashLower.includes("raised");
  const isSashClosed = !isSashCertified && !isSashRaised;
  const sashState: BadgeState = isSashRaised
    ? "alert"
    : isSashCertified
      ? "ok"
      : "neutral";

  const surfacesRaw = cabinet.get("Surfaces") ?? "not yet disinfected";
  const surfacesLower = surfacesRaw.toLowerCase();
  const isWaterSurface = surfacesLower.includes("water");
  const isBleachSurface = surfacesLower.includes("bleach");
  const disinfectEntry = latestActionEntry(run.log, "disinfect_interior");
  const rinseEntry = latestActionEntry(run.log, "rinse_sterile_water");
  const rinsedAfterBleach =
    Boolean(rinseEntry) &&
    (!disinfectEntry || rinseEntry!.index > disinfectEntry.index);
  const surfacesState: BadgeState = surfacesLower.includes("not yet")
    ? "neutral"
    : isWaterSurface
      ? "alert"
      : isBleachSurface && !rinsedAfterBleach
        ? "warn"
        : "ok";

  const towelingRaw = cabinet.get("Toweling") ?? "none";
  const towelingLower = towelingRaw.toLowerCase();
  const towelingOnGrille =
    towelingLower.includes("front grille") ||
    towelingLower.includes("front_grille");
  const towelingOnSurface =
    towelingLower.includes("work surface") ||
    towelingLower.includes("work_surface");

  const armsRaw = cabinet.get("Arms") ?? "outside";
  const subcultureRaw = cabinet.get("Subculture") ?? "0 of 3 steps done";

  const insideRows = panelRows(run, "Inside the cabinet");
  const loadedItems = insideRows.filter(([k]) => k !== "—" && k !== "-");
  const itemOnGrille = loadedItems.some(([, v]) =>
    v.toLowerCase().includes("front grille"),
  );
  const grilleBlocked = towelingOnGrille || itemOnGrille;

  const spillPanel = panelMap(run, "Spill");
  const hasSpillPanel = spillPanel.size > 0;

  let lastSpillLogIndex = -1;
  let logSpillSize = "";
  let logSpillText = "";
  for (const entry of run.log) {
    for (const ev of entry.events) {
      const dataSpill = ev.data?.spill;
      const mentionsSpill =
        typeof dataSpill === "string" ||
        (ev.kind === "consequence" && /spill|splash|floods/i.test(ev.text));
      if (mentionsSpill) {
        lastSpillLogIndex = entry.index;
        if (typeof dataSpill === "string") {
          logSpillSize = dataSpill;
        } else if (/floods|grilles/i.test(ev.text)) {
          logSpillSize = "large";
        } else {
          logSpillSize = "small";
        }
        logSpillText = ev.text;
      }
    }
  }

  const wipeAfterSpill = latestActionEntry(run.log, "wipe_down_interior");
  const discardAfterSpill = latestActionEntry(run.log, "discard_towels");
  const resolvedInLog =
    lastSpillLogIndex >= 0 &&
    Boolean(wipeAfterSpill && wipeAfterSpill.index > lastSpillLogIndex) &&
    Boolean(discardAfterSpill && discardAfterSpill.index > lastSpillLogIndex);

  const spillActive =
    hasSpillPanel || (lastSpillLogIndex >= 0 && !resolvedInLog);
  const spillResolved = !spillActive && lastSpillLogIndex >= 0 && resolvedInLog;
  const spillSize = spillPanel.get("Size") ?? (logSpillSize || "small");
  const spillStatus = spillPanel.get("Status") ?? (logSpillText || "untreated");

  const inspectEntry = latestActionEntry(run.log, "inspect_cabinet");
  const closeDrainEntry = latestActionEntry(run.log, "close_drain_valve");
  const inspectDrain = inspectEntry?.events.find((e) => e.kind === "readout")
    ?.data?.drain_valve;
  let drainStatus = "unchecked";
  if (
    closeDrainEntry &&
    (!inspectEntry || closeDrainEntry.index > inspectEntry.index)
  ) {
    drainStatus = "closed";
  } else if (inspectDrain === "open" || inspectDrain === "closed") {
    drainStatus = inspectDrain;
  }

  const flameActive = Boolean(latestActionEntry(run.log, "light_burner"));
  const outOfService = Boolean(
    latestActionEntry(run.log, "report_out_of_service"),
  );

  let containmentLabel = "Nominal";
  let containmentState: BadgeState =
    blowerOn && isSashCertified && !flameActive ? "ok" : "neutral";
  if (outOfService) {
    containmentLabel = "Out of service";
    containmentState = "alert";
  } else if (spillActive) {
    containmentLabel = `ACTIVE (${spillSize} spill)`;
    containmentState = "alert";
  } else if (grilleBlocked) {
    containmentLabel = "Front grille blocked";
    containmentState = "alert";
  } else if (certExpired) {
    containmentLabel = `Cert expired (${certMonths} mo)`;
    containmentState = "alert";
  } else if (flameActive) {
    containmentLabel = "Open flame disruption";
    containmentState = "alert";
  } else if (spillResolved) {
    containmentLabel = "Spill resolved";
    containmentState = "ok";
  } else if (towelingOnSurface) {
    containmentLabel = "Toweling on work surface";
    containmentState = "ok";
  }

  const sashDisplay =
    sashLower === "certified" ? "certified (working height)" : sashRaw;

  const badges: StatusBadge[] = [
    { label: `Blower: ${blowerRaw}`, state: blowerState },
    { label: `Sash: ${sashDisplay}`, state: sashState },
    {
      label: `Surfaces: ${surfacesRaw}${isBleachSurface && rinsedAfterBleach ? " (rinsed)" : ""}`,
      state: surfacesState,
    },
    {
      label: `Spill / Containment: ${containmentLabel}`,
      state: containmentState,
    },
  ];

  const sashY = isSashRaised ? 70 : isSashCertified ? 104 : 146;
  const airflowDisturbed = isSashRaised || flameActive || grilleBlocked;
  const downflowStroke = !blowerOn
    ? "var(--graph-border)"
    : airflowDisturbed
      ? "var(--warn-ink)"
      : "var(--pine)";
  const inflowActive = blowerOn && !isSashClosed && !grilleBlocked;

  const svg = (
    <>
      {/* Left/Center: Class II BSC cross-section */}
      <rect
        x="18"
        y="16"
        width="366"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke="var(--graph-axis)"
        strokeWidth="2"
      />

      {/* Top HEPA supply plenum */}
      <rect
        x="26"
        y="22"
        width="350"
        height="26"
        rx="4"
        fill={blowerOn ? "var(--ok-bg)" : "var(--wash)"}
        stroke={adaptiveThemeStroke(blowerState)}
        strokeWidth="1.5"
      />
      <text
        x="201"
        y="39"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        HEPA Supply Plenum · Blower {blowerOn ? "ON" : "OFF"}
      </text>

      {/* Interior work chamber frame */}
      <rect
        x="26"
        y="52"
        width="350"
        height="114"
        rx="3"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
        strokeWidth="1.2"
      />

      {/* Vertical HEPA downflow arrows */}
      {[86, 162, 238, 314].map((ax) => (
        <g key={ax}>
          <line
            x1={ax}
            y1="56"
            x2={ax}
            y2="132"
            stroke={downflowStroke}
            strokeWidth={blowerOn ? "1.8" : "1.2"}
            strokeDasharray={!blowerOn || airflowDisturbed ? "4 3" : undefined}
          />
          {blowerOn && (
            <polygon
              points={`${ax - 4},126 ${ax + 4},126 ${ax},135`}
              fill={downflowStroke}
            />
          )}
        </g>
      ))}

      {/* Certified sash height index mark */}
      <line
        x1="364"
        y1="104"
        x2="376"
        y2="104"
        stroke="var(--pine)"
        strokeWidth="2"
      />
      <text
        x="361"
        y="101"
        textAnchor="end"
        fontSize="8"
        fontWeight="600"
        fill="var(--ok-ink)"
      >
        Cert. mark
      </text>

      {/* Movable glass sash panel & handle bar */}
      <rect
        x="28"
        y="52"
        width="346"
        height={Math.max(8, sashY - 52)}
        fill={isSashRaised ? "var(--alert-bg)" : "var(--avail-bg)"}
        fillOpacity={isSashClosed ? 0.36 : 0.24}
      />
      <rect
        x="28"
        y={sashY - 12}
        width="346"
        height="14"
        rx="2"
        fill={themeFill(sashState)}
        stroke={adaptiveThemeStroke(sashState)}
        strokeWidth="1.6"
      />
      <text
        x="201"
        y={sashY - 2}
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(sashState)}
      >
        {isSashRaised
          ? "Sash: RAISED ABOVE CERTIFIED HEIGHT (ALARM)"
          : isSashCertified
            ? "Sash: working height (certified)"
            : "Sash: closed"}
      </text>

      {/* Work surface deck */}
      <rect
        x="96"
        y="148"
        width="210"
        height="16"
        rx="2"
        fill={spillActive ? "var(--alert-bg)" : themeFill(surfacesState)}
        stroke={
          spillActive
            ? "var(--legend-secondary)"
            : adaptiveThemeStroke(surfacesState)
        }
        strokeWidth="1.5"
      />
      {towelingOnSurface && !spillActive && (
        <>
          <rect
            x="114"
            y="151"
            width="174"
            height="10"
            rx="2"
            fill="var(--avail-bg)"
            stroke="var(--legend-tertiary)"
            strokeWidth="1"
          />
          <text
            x="201"
            y="159"
            textAnchor="middle"
            fontSize="8"
            fontWeight="700"
            fill="var(--avail-ink)"
          >
            Absorbent toweling (work surface)
          </text>
        </>
      )}
      {!towelingOnSurface && !spillActive && (
        <text
          x="201"
          y="159"
          textAnchor="middle"
          fontSize="8.5"
          fontWeight="600"
          fill="var(--graph-text)"
        >
          Work surface ({surfacesRaw})
        </text>
      )}
      {spillActive && (
        <>
          <rect
            x="112"
            y="144"
            width="178"
            height="20"
            rx="8"
            fill="var(--alert-bg)"
            stroke="var(--legend-secondary)"
            strokeWidth="2"
          />
          <text
            x="201"
            y="157"
            textAnchor="middle"
            fontSize="9"
            fontWeight="700"
            fill="var(--alert-ink)"
          >
            {spillSize === "large"
              ? "LARGE SPILL (GRILLES!)"
              : "SURFACE SPILL ACTIVE"}
          </text>
        </>
      )}

      {/* Front intake grille & Rear exhaust grille */}
      <rect
        x="28"
        y="148"
        width="64"
        height="16"
        rx="2"
        fill={grilleBlocked ? "var(--alert-bg)" : "var(--wash)"}
        stroke={grilleBlocked ? "var(--legend-secondary)" : "var(--graph-axis)"}
        strokeWidth={grilleBlocked ? "2" : "1.2"}
      />
      {grilleBlocked ? (
        <text
          x="60"
          y="159"
          textAnchor="middle"
          fontSize="8.5"
          fontWeight="700"
          fill="var(--alert-ink)"
        >
          BLOCKED!
        </text>
      ) : (
        [38, 48, 58, 68, 78].map((gx) => (
          <line
            key={gx}
            x1={gx}
            y1="150"
            x2={gx}
            y2="162"
            stroke="var(--graph-axis)"
            strokeWidth="1.2"
          />
        ))
      )}

      <rect
        x="310"
        y="148"
        width="64"
        height="16"
        rx="2"
        fill="var(--wash)"
        stroke="var(--graph-axis)"
        strokeWidth="1.2"
      />
      {[320, 330, 340, 350, 360].map((gx) => (
        <line
          key={gx}
          x1={gx}
          y1="150"
          x2={gx}
          y2="162"
          stroke="var(--graph-axis)"
          strokeWidth="1.2"
        />
      ))}

      {/* Front grille inflow arrows */}
      {[42, 60, 78].map((ix) => (
        <g key={ix}>
          <line
            x1={ix}
            y1="181"
            x2={ix}
            y2="167"
            stroke={
              inflowActive ? "var(--legend-tertiary)" : "var(--graph-border)"
            }
            strokeWidth={inflowActive ? "1.8" : "1.1"}
            strokeDasharray={inflowActive ? undefined : "2 2"}
          />
          {inflowActive && (
            <polygon
              points={`${ix - 3.5},172 ${ix + 3.5},172 ${ix},165`}
              fill="var(--legend-tertiary)"
            />
          )}
        </g>
      ))}
      <text
        x="60"
        y="194"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="600"
        fill={
          grilleBlocked
            ? "var(--alert-ink)"
            : inflowActive
              ? "var(--avail-ink)"
              : "var(--muted)"
        }
      >
        {grilleBlocked
          ? "Grille blocked"
          : inflowActive
            ? "Front inflow"
            : "Front grille"}
      </text>
      <text
        x="342"
        y="194"
        textAnchor="middle"
        fontSize="8.5"
        fill="var(--muted)"
      >
        Rear grille
      </text>

      {/* Under-deck drain pan */}
      <rect
        x="98"
        y="170"
        width="206"
        height="26"
        rx="4"
        fill={
          drainStatus === "open" && spillActive && spillSize === "large"
            ? "var(--alert-bg)"
            : "var(--wash)"
        }
        stroke={
          drainStatus === "open" && spillActive && spillSize === "large"
            ? "var(--legend-secondary)"
            : "var(--graph-border)"
        }
        strokeWidth="1.3"
      />
      <text
        x="201"
        y="186"
        textAnchor="middle"
        fontSize="9"
        fontWeight="600"
        fill={
          drainStatus === "open" && spillActive && spillSize === "large"
            ? "var(--alert-ink)"
            : "var(--graph-text)"
        }
      >
        Drain pan · Valve: {drainStatus}
        {flameActive ? " · FLAME!" : ""}
      </text>

      {/* Right sidebar: Cabinet Status */}
      <rect
        x="394"
        y="16"
        width="228"
        height="88"
        rx="7"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1.4"
      />
      <text
        x="406"
        y="34"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Cabinet Telemetry
      </text>
      <text
        x="406"
        y="50"
        fontSize="9.5"
        fontWeight={certExpired ? "700" : "400"}
        fill={certExpired ? "var(--alert-ink)" : "var(--graph-text)"}
      >
        Cert: {certRaw ?? "not inspected"}
        {certExpired ? " (EXPIRED)" : ""}
      </text>
      <text x="406" y="65" fontSize="9.5" fill="var(--graph-text)">
        Blower: {truncate(blowerRaw, 26)}
      </text>
      <text x="406" y="80" fontSize="9.5" fill="var(--muted)">
        Subculture: {subcultureRaw}
      </text>
      <text x="406" y="95" fontSize="9.5" fill="var(--muted)">
        Arms: {armsRaw} · Loaded: {loadedItems.length}
      </text>

      {/* Right sidebar: Spill & Containment Monitor */}
      <rect
        x="394"
        y="112"
        width="228"
        height="92"
        rx="7"
        fill={themeFill(containmentState)}
        stroke={adaptiveThemeStroke(containmentState)}
        strokeWidth="1.6"
      />
      <text
        x="406"
        y="130"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Spill &amp; Containment
      </text>
      <text
        x="406"
        y="147"
        fontSize="10"
        fontWeight="700"
        fill={themeInk(containmentState)}
      >
        {spillActive
          ? `ACTIVE ${spillSize.toUpperCase()} SPILL`
          : grilleBlocked
            ? "FRONT GRILLE BLOCKED"
            : outOfService
              ? "TAGGED OUT OF SERVICE"
              : spillResolved
                ? "Spill decontaminated"
                : "Airflow containment nominal"}
      </text>
      <text x="406" y="164" fontSize="9" fill="var(--graph-text)">
        {spillActive
          ? truncate(spillStatus, 34)
          : `Surfaces: ${truncate(surfacesRaw, 24)}`}
      </text>
      <text x="406" y="179" fontSize="9" fill="var(--muted)">
        Toweling: {towelingRaw}
      </text>
      <text x="406" y="194" fontSize="8.8" fill="var(--muted)">
        {spillActive
          ? "Cover, pour outside-in, 20–30 min"
          : certExpired
            ? "Do not use (>12 mo since cert)"
            : "Work ≥ 4 in behind front grille"}
      </text>
    </>
  );

  return {
    heading: "Class II biological safety cabinet & airflow schematic",
    caption:
      "Mirrors visible blower purge state, sash height, HEPA downflow and front inflow curtain, surface disinfection, toweling placement, and active spill status.",
    badges,
    svg,
  };
}

/* 2. Autoclave Waste-Load Validation --------------------------------------- */

export function buildAutoclaveView(run: BenchRun): SchematicView {
  const setup = panelMap(run, "Validation set-up");
  const loadRaw = setup.get("Load") ?? "not prepared";
  const loadPrepared = loadRaw !== "not prepared";
  const loadMass = loadPrepared ? parseFirstNumber(loadRaw) : null;
  const bagTight = loadRaw.includes("tightly sealed");
  const inTray = loadRaw.includes("in tray");
  const overCapacity = loadMass !== null && loadMass > 10;
  const loadState: BadgeState = !loadPrepared
    ? "neutral"
    : bagTight || !inTray || overCapacity
      ? "alert"
      : "ok";

  const tcRaw = setup.get("Thermocouples") ?? "none";
  const tcList =
    tcRaw === "none"
      ? []
      : tcRaw
          .split(",")
          .map((s) => s.trim().toLowerCase())
          .filter(Boolean);
  const tcAtCentre = tcList.includes("centre") || tcList.includes("center");
  const tcAtTop = tcList.includes("top");
  const tcAtDrain = tcList.includes("drain");
  const tcState: BadgeState =
    tcList.length === 0 ? "neutral" : tcAtCentre ? "ok" : "warn";

  const biRaw = setup.get("Biological indicators") ?? "none";
  const biList =
    biRaw === "none"
      ? []
      : biRaw
          .split(",")
          .map((s) => s.trim().toLowerCase())
          .filter(Boolean);
  const biAtCentre = biList.includes("centre") || biList.includes("center");
  const biAtTop = biList.includes("top");
  const biAtDrain = biList.includes("drain");
  const dValLabel = setup.get("Indicator lot label") ?? null;

  const ctrlKept =
    (setup.get("Positive control kept") ?? "no").toLowerCase() === "yes";

  const cyclePanel = panelMap(run, "Cycle");
  const cycleEntry = latestActionEntry(run.log, "run_cycle");
  const cycleRun = cyclePanel.size > 0 || Boolean(cycleEntry);
  const setPointRaw = cyclePanel.get("Set point") ?? "";
  const exposureRaw = cyclePanel.get("Exposure") ?? "";

  const cycleReadout = cycleEntry?.events.find((e) => e.kind === "readout");
  const tcDataRaw = cycleReadout?.data?.thermocouples;
  const tcData =
    tcDataRaw && typeof tcDataRaw === "object"
      ? (tcDataRaw as Record<string, string>)
      : {};
  const centreTcStatus = tcData.centre ?? tcData.center;
  const airPocketAlert =
    (cycleEntry?.events.some((e) => e.kind === "consequence") ?? false) ||
    (centreTcStatus?.includes("never reached") ?? false);

  const biResults = panelMap(run, "Indicator results");
  const readBisEntry = latestActionEntry(run.log, "read_bis");
  const readBisData = readBisEntry?.events.find(
    (e) => e.kind === "readout",
  )?.data;
  const effectiveBiResults = new Map<string, string>(biResults);
  if (effectiveBiResults.size === 0 && readBisData) {
    for (const [k, v] of Object.entries(readBisData)) {
      if (typeof v === "string") effectiveBiResults.set(k, v);
    }
  }

  const processedBis = Array.from(effectiveBiResults.entries()).filter(
    ([k]) => k !== "control",
  );
  const anyProcessedGrowth = processedBis.some(([, v]) => v === "growth");
  const allProcessedNoGrowth =
    processedBis.length > 0 && processedBis.every(([, v]) => v === "no growth");
  const biState: BadgeState = anyProcessedGrowth
    ? "alert"
    : allProcessedNoGrowth && biAtCentre
      ? "ok"
      : biList.length === 0
        ? "neutral"
        : biAtCentre
          ? "ok"
          : "warn";

  const ctrlResult = effectiveBiResults.get("control");
  const ctrlState: BadgeState = !ctrlKept
    ? cycleRun
      ? "warn"
      : "neutral"
    : ctrlResult === "no growth"
      ? "alert"
      : "ok";

  const incEntry = latestActionEntry(run.log, "incubate_bis");
  const incText = incEntry?.events[0]?.text ?? "";
  const cycleRecorded = Boolean(latestActionEntry(run.log, "record_cycle"));

  const badges: StatusBadge[] = [
    {
      label: loadPrepared
        ? `Load: ${loadMass ?? "?"} kg (${bagTight ? "sealed!" : "loose"}${inTray ? ", tray" : ", no tray"})`
        : "Load: not prepared",
      state: loadState,
    },
    { label: `Thermocouples: ${tcRaw}`, state: tcState },
    {
      label:
        processedBis.length > 0
          ? `BI Strip: ${anyProcessedGrowth ? "GROWTH detected" : "no growth"}`
          : `BI Strip: ${biRaw}`,
      state: biState,
    },
    {
      label: !ctrlKept
        ? "Positive Control: not kept"
        : ctrlResult
          ? `Positive Control: ${ctrlResult}`
          : "Positive Control: kept",
      state: ctrlState,
    },
  ];

  const centreLagMatch = centreTcStatus?.match(
    /after\s+(\d+(?:\.\d+)?)\s*min/i,
  );
  const centreLagSummary = airPocketAlert
    ? "Plateaued ~100 °C (air trap!)"
    : centreLagMatch
      ? `Reached temp in ${centreLagMatch[1]} min`
      : centreTcStatus
        ? truncate(centreTcStatus, 30)
        : cycleRun
          ? "Centre TC not placed"
          : "Awaiting steam cycle";

  const svg = (
    <>
      {/* Left: Pressurized Autoclave Chamber */}
      <rect
        x="18"
        y="18"
        width="348"
        height="184"
        rx="14"
        fill="var(--wash)"
        stroke="var(--graph-axis)"
        strokeWidth="2.2"
      />
      <rect
        x="30"
        y="30"
        width="324"
        height="154"
        rx="8"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1.4"
      />
      <text
        x="192"
        y="46"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Steam Chamber ·{" "}
        {cycleRun
          ? `${setPointRaw || "121 °C"} / ${exposureRaw || "run"}`
          : "Standby"}
      </text>

      {/* Leak-proof tray */}
      <rect
        x="70"
        y="148"
        width="244"
        height="22"
        rx="4"
        fill={
          !loadPrepared
            ? "var(--wash)"
            : inTray
              ? "var(--ok-bg)"
              : "var(--alert-bg)"
        }
        stroke={
          !loadPrepared
            ? "var(--graph-border)"
            : inTray
              ? "var(--pine)"
              : "var(--legend-secondary)"
        }
        strokeWidth="1.5"
        strokeDasharray={!loadPrepared || !inTray ? "4 2" : undefined}
      />
      <text
        x="192"
        y="163"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill={
          !loadPrepared
            ? "var(--muted)"
            : inTray
              ? "var(--ok-ink)"
              : "var(--alert-ink)"
        }
      >
        {!loadPrepared
          ? "Chamber shelf / tray bay"
          : inTray
            ? "Leak-proof containment tray"
            : "No tray (bag directly on shelf!)"}
      </text>

      {/* Waste bag / load geometry */}
      {loadPrepared ? (
        <g>
          {/* Bag neck & closure */}
          <rect
            x="160"
            y="54"
            width="64"
            height="16"
            rx="4"
            fill={bagTight ? "var(--alert-bg)" : "var(--ok-bg)"}
            stroke={bagTight ? "var(--legend-secondary)" : "var(--pine)"}
            strokeWidth="1.5"
          />
          <text
            x="192"
            y="65"
            textAnchor="middle"
            fontSize="8.5"
            fontWeight="700"
            fill={bagTight ? "var(--alert-ink)" : "var(--ok-ink)"}
          >
            {bagTight ? "SEALED!" : "Loose vent"}
          </text>
          {/* Bag body */}
          <rect
            x="104"
            y="68"
            width="176"
            height="80"
            rx="16"
            fill={
              bagTight || overCapacity ? "var(--alert-bg)" : "var(--warn-bg)"
            }
            stroke={adaptiveThemeStroke(loadState)}
            strokeWidth="1.7"
          />
          <text
            x="192"
            y="85"
            textAnchor="middle"
            fontSize="9.5"
            fontWeight="700"
            fill="var(--graph-text)"
          >
            {loadMass !== null ? `${loadMass} kg` : "Waste"} load
            {overCapacity ? " (OVER 10 kg!)" : ""}
          </text>
          {/* Cold-spot target zone at centre */}
          <ellipse
            cx="192"
            cy="115"
            rx="54"
            ry="20"
            fill="var(--paper)"
            fillOpacity="0.65"
            stroke="var(--graph-axis)"
            strokeWidth="1.1"
            strokeDasharray="3 3"
          />
          <text
            x="192"
            y="142"
            textAnchor="middle"
            fontSize="8"
            fontWeight="600"
            fill="var(--muted)"
          >
            Cold spot (centre)
          </text>
        </g>
      ) : (
        <g>
          <rect
            x="104"
            y="68"
            width="176"
            height="80"
            rx="16"
            fill="var(--wash)"
            stroke="var(--graph-border)"
            strokeWidth="1.3"
            strokeDasharray="5 4"
          />
          <text
            x="192"
            y="112"
            textAnchor="middle"
            fontSize="10"
            fill="var(--muted)"
          >
            Prepare waste load to place probes
          </text>
        </g>
      )}

      {/* Centre thermocouple probe + lead wire */}
      <line
        x1="30"
        y1="115"
        x2="156"
        y2="115"
        stroke={
          tcAtCentre
            ? adaptiveThemeStroke(airPocketAlert ? "alert" : "ok")
            : "var(--graph-border)"
        }
        strokeWidth={tcAtCentre ? "1.8" : "1.1"}
        strokeDasharray={tcAtCentre ? undefined : "4 3"}
      />
      <rect
        x="154"
        y="106"
        width="26"
        height="18"
        rx="4"
        fill={
          tcAtCentre
            ? themeFill(airPocketAlert ? "alert" : "ok")
            : "var(--wash)"
        }
        stroke={
          tcAtCentre
            ? adaptiveThemeStroke(airPocketAlert ? "alert" : "ok")
            : "var(--graph-border)"
        }
        strokeWidth="1.5"
        strokeDasharray={tcAtCentre ? undefined : "3 2"}
      />
      <text
        x="167"
        y="118"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill={
          tcAtCentre
            ? themeInk(airPocketAlert ? "alert" : "ok")
            : "var(--muted)"
        }
      >
        TC
      </text>

      {/* Centre BI ampoule */}
      <rect
        x="204"
        y="106"
        width="26"
        height="18"
        rx="7"
        fill={biAtCentre ? themeFill(biState) : "var(--wash)"}
        stroke={
          biAtCentre ? adaptiveThemeStroke(biState) : "var(--graph-border)"
        }
        strokeWidth="1.5"
        strokeDasharray={biAtCentre ? undefined : "3 2"}
      />
      <text
        x="217"
        y="118"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill={biAtCentre ? themeInk(biState) : "var(--muted)"}
      >
        BI
      </text>

      {/* Optional top markers */}
      {tcAtTop && (
        <g>
          <rect
            x="114"
            y="72"
            width="24"
            height="14"
            rx="3"
            fill="var(--ok-bg)"
            stroke="var(--pine)"
            strokeWidth="1.2"
          />
          <text
            x="126"
            y="82"
            textAnchor="middle"
            fontSize="7.5"
            fontWeight="700"
            fill="var(--ok-ink)"
          >
            TC
          </text>
        </g>
      )}
      {biAtTop && (
        <g>
          <rect
            x="246"
            y="72"
            width="24"
            height="14"
            rx="6"
            fill="var(--avail-bg)"
            stroke="var(--legend-tertiary)"
            strokeWidth="1.2"
          />
          <text
            x="258"
            y="82"
            textAnchor="middle"
            fontSize="7.5"
            fontWeight="700"
            fill="var(--avail-ink)"
          >
            BI
          </text>
        </g>
      )}

      {/* Chamber drain port */}
      <rect
        x="36"
        y="156"
        width="28"
        height="24"
        rx="4"
        fill={tcAtDrain || biAtDrain ? "var(--ok-bg)" : "var(--wash)"}
        stroke={tcAtDrain || biAtDrain ? "var(--pine)" : "var(--graph-border)"}
        strokeWidth="1.3"
      />
      <text
        x="50"
        y="171"
        textAnchor="middle"
        fontSize="8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Drain
      </text>

      {/* Bottom chamber footer */}
      <text
        x="192"
        y="196"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="600"
        fill="var(--muted)"
      >
        TC: {tcRaw} · BI: {biRaw}
      </text>

      {/* Right Top: Cycle & Cold-Spot Telemetry */}
      <rect
        x="378"
        y="16"
        width="244"
        height="94"
        rx="7"
        fill="var(--paper)"
        stroke={
          airPocketAlert ? "var(--legend-secondary)" : "var(--graph-border)"
        }
        strokeWidth="1.5"
      />
      <text
        x="390"
        y="34"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Cycle &amp; Cold-Spot Readout
      </text>
      <text x="390" y="51" fontSize="9.5" fill="var(--graph-text)">
        Cycle:{" "}
        {cycleRun
          ? `${setPointRaw || "121 °C"} for ${exposureRaw || "—"}`
          : "not yet run"}
      </text>
      <text
        x="390"
        y="67"
        fontSize="9.5"
        fontWeight="700"
        fill={
          airPocketAlert
            ? "var(--alert-ink)"
            : centreLagMatch
              ? "var(--ok-ink)"
              : "var(--muted)"
        }
      >
        Centre: {centreLagSummary}
      </text>
      <text x="390" y="83" fontSize="9" fill="var(--muted)">
        {dValLabel ? truncate(dValLabel, 34) : "Lot D₁₂₁: place BI to inspect"}
      </text>
      <text x="390" y="99" fontSize="9" fill="var(--muted)">
        Autoclave log: {cycleRecorded ? "cycle recorded" : "not recorded"}
      </text>

      {/* Right Bottom: Biological Indicators & Positive Control */}
      <rect
        x="378"
        y="118"
        width="244"
        height="86"
        rx="7"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1.4"
      />
      <text
        x="390"
        y="134"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        BI Ampoules &amp; Positive Control
      </text>

      {/* Processed BI sub-box */}
      <rect
        x="386"
        y="141"
        width="110"
        height="43"
        rx="5"
        fill={themeFill(biState)}
        stroke={adaptiveThemeStroke(biState)}
        strokeWidth="1.4"
      />
      <rect
        x="393"
        y="149"
        width="10"
        height="26"
        rx="5"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(biState)}
        strokeWidth="1.4"
      />
      <rect
        x="395"
        y="162"
        width="6"
        height="11"
        rx="3"
        fill={
          anyProcessedGrowth
            ? "var(--legend-secondary)"
            : "var(--legend-tertiary)"
        }
      />
      <text
        x="410"
        y="158"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Processed BI
      </text>
      <text
        x="410"
        y="173"
        fontSize="8.8"
        fontWeight="700"
        fill={themeInk(biState)}
      >
        {processedBis.length > 0
          ? anyProcessedGrowth
            ? "GROWTH!"
            : "No growth"
          : biAtCentre
            ? "At centre"
            : biList.length > 0
              ? "Not centre"
              : "None"}
      </text>

      {/* Positive Control sub-box */}
      <rect
        x="504"
        y="141"
        width="110"
        height="43"
        rx="5"
        fill={themeFill(ctrlState)}
        stroke={adaptiveThemeStroke(ctrlState)}
        strokeWidth="1.4"
      />
      <rect
        x="511"
        y="149"
        width="10"
        height="26"
        rx="5"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(ctrlState)}
        strokeWidth="1.4"
      />
      {ctrlKept && (
        <rect
          x="513"
          y="162"
          width="6"
          height="11"
          rx="3"
          fill={
            ctrlResult === "no growth"
              ? "var(--legend-secondary)"
              : "var(--pine)"
          }
        />
      )}
      <text
        x="528"
        y="158"
        fontSize="9"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Pos. Control
      </text>
      <text
        x="528"
        y="173"
        fontSize="8.8"
        fontWeight="700"
        fill={themeInk(ctrlState)}
      >
        {!ctrlKept
          ? "Not kept"
          : ctrlResult === "growth"
            ? "Growth (OK)"
            : ctrlResult === "no growth"
              ? "NO GROWTH!"
              : "Kept aside"}
      </text>

      <text
        x="500"
        y="197"
        textAnchor="middle"
        fontSize="8.5"
        fill="var(--muted)"
      >
        {incText ? truncate(incText, 40) : "Incubate 55–60 °C for ≥ 24 h"}
      </text>
    </>
  );

  return {
    heading: "Autoclave waste-load validation & cold-spot schematic",
    caption:
      "Displays waste-bag closure, tray containment, centre/top/drain thermocouples and biological indicators, positive control status, and cycle or incubation readouts.",
    badges,
    svg,
  };
}

/* 3. Micropipette Gravimetric Verification ---------------------------------- */

export function buildPipetteView(run: BenchRun): SchematicView {
  const pipette = panelMap(run, "Pipette");
  const nominalVol = parseFirstNumber(pipette.get("Pipette")) ?? 1000;
  const volRaw = pipette.get("Volume setting") ?? "500 µL";
  const volUl = parseFirstNumber(volRaw) ?? 500;
  const atNominal = Math.abs(volUl - nominalVol) < 0.01;
  const volState: BadgeState = atNominal ? "ok" : "warn";

  const tipRaw = pipette.get("Tip") ?? "none";
  const tipFitted = tipRaw.toLowerCase() !== "none";
  const tipPrewet =
    tipRaw.toLowerCase().includes("pre-wetted") ||
    tipRaw.toLowerCase().includes("prewetted");
  const tipState: BadgeState = !tipFitted
    ? "neutral"
    : tipPrewet
      ? "ok"
      : "warn";

  const inTipRaw = pipette.get("In tip") ?? "nothing";
  const hasLiquid = !inTipRaw.toLowerCase().includes("nothing");

  const bench = panelMap(run, "Bench");
  const balanceRaw =
    bench.get("Balance") ?? "0.0 mg displayed (readability 0.1 mg)";
  const balanceMg = parseFirstNumber(balanceRaw) ?? 0;
  const readabilityMatch = balanceRaw.match(
    /readability\s+(\d+(?:\.\d+)?)\s*mg/i,
  );
  const readabilityMg = readabilityMatch ? readabilityMatch[1] : "0.1";
  const isTared = Math.abs(balanceMg) < 0.05;

  const tempRaw = bench.get("Water temperature") ?? "not measured";
  const tempC = tempRaw.toLowerCase().includes("not measured")
    ? null
    : parseFirstNumber(tempRaw);
  const zVal = tempC !== null ? computeWaterZFactor(tempC) : null;
  const balTempState: BadgeState = tempC !== null ? "ok" : "warn";

  const repCount = parseFirstNumber(bench.get("Readings recorded")) ?? 0;
  const targetReps = 10;
  const repState: BadgeState =
    repCount >= targetReps ? "ok" : repCount > 0 ? "warn" : "neutral";

  const readingsRows = panelRows(run, "Your balance readings");
  const lastReading = readingsRows.length
    ? readingsRows[readingsRows.length - 1][1]
    : null;

  const badges: StatusBadge[] = [
    {
      label: `Volume: ${volUl} µL${atNominal ? " (nominal)" : ` (target ${nominalVol} µL)`}`,
      state: volState,
    },
    { label: `Tip: ${tipRaw}`, state: tipState },
    {
      label: `Balance / Temp: ${balanceMg.toFixed(1)} mg · ${
        tempC !== null && zVal !== null
          ? `${tempC.toFixed(1)} °C (Z=${zVal.toFixed(4)})`
          : "temp unmeasured"
      }`,
      state: balTempState,
    },
    { label: `Replicates: ${repCount}/${targetReps}`, state: repState },
  ];

  const liquidFraction = Math.max(0.25, Math.min(1, volUl / nominalVol));
  const liquidTopY = 190 - liquidFraction * 36;
  const liquidHalfTop = 2 + (190 - liquidTopY) * 0.085;
  const vesselWaterH =
    balanceMg > 0
      ? Math.max(6, Math.min(28, (balanceMg / Math.max(1000, nominalVol)) * 22))
      : 0;

  const svg = (
    <>
      {/* Left: Micropipette Assembly */}
      <rect
        x="18"
        y="16"
        width="182"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1.5"
      />
      <text
        x="109"
        y="34"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Air-Displacement Pipette
      </text>

      {/* Stylized pipette centered at x=62 */}
      <rect
        x="53"
        y="44"
        width="18"
        height="7"
        rx="2"
        fill="var(--graph-axis)"
      />
      <rect x="59" y="51" width="6" height="9" fill="var(--graph-border)" />
      <rect
        x="46"
        y="60"
        width="32"
        height="54"
        rx="5"
        fill="var(--ok-bg)"
        stroke="var(--pine)"
        strokeWidth="1.6"
      />
      <rect
        x="50"
        y="72"
        width="24"
        height="22"
        rx="2"
        fill="var(--paper)"
        stroke="var(--graph-border)"
      />
      <text
        x="62"
        y="86"
        textAnchor="middle"
        fontSize="8.2"
        fontWeight="700"
        fill={atNominal ? "var(--ok-ink)" : "var(--warn-ink)"}
      >
        {volUl}
      </text>
      <polygon
        points="52,114 72,114 68,142 56,142"
        fill="var(--wash)"
        stroke="var(--graph-axis)"
        strokeWidth="1.3"
      />

      {/* Fitted tip & liquid column */}
      {tipFitted ? (
        <g>
          <polygon
            points="56,142 68,142 64,192 60,192"
            fill={tipPrewet ? "var(--avail-bg)" : "var(--warn-bg)"}
            stroke={adaptiveThemeStroke(tipState)}
            strokeWidth="1.5"
          />
          {hasLiquid && (
            <polygon
              points={`${(62 - liquidHalfTop).toFixed(1)},${liquidTopY.toFixed(1)} ${(62 + liquidHalfTop).toFixed(1)},${liquidTopY.toFixed(1)} 63.8,190 60.2,190`}
              fill="var(--legend-tertiary)"
              fillOpacity="0.82"
            />
          )}
        </g>
      ) : (
        <polygon
          points="56,142 68,142 64,192 60,192"
          fill="none"
          stroke="var(--graph-border)"
          strokeWidth="1.2"
          strokeDasharray="3 3"
        />
      )}

      {/* Pipette side annotations */}
      <text
        x="94"
        y="64"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Volume setting
      </text>
      <text
        x="94"
        y="79"
        fontSize="11.5"
        fontWeight="700"
        fill={themeInk(volState)}
      >
        {volUl} µL
      </text>
      <text x="94" y="92" fontSize="8.5" fill="var(--muted)">
        Nominal: {nominalVol} µL
      </text>

      <text
        x="94"
        y="118"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Tip
      </text>
      <text
        x="94"
        y="132"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(tipState)}
      >
        {!tipFitted
          ? "None fitted"
          : tipPrewet
            ? "Pre-wetted"
            : "Dry (pre-wet!)"}
      </text>

      <text
        x="94"
        y="158"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        In tip
      </text>
      <text
        x="94"
        y="172"
        fontSize="9.5"
        fontWeight="600"
        fill={hasLiquid ? "var(--avail-ink)" : "var(--muted)"}
      >
        {hasLiquid ? `Water (~${volUl} µL)` : "Empty"}
      </text>

      {/* Center: Analytical Balance & Weighing Vessel */}
      <rect
        x="212"
        y="16"
        width="202"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1.5"
      />
      <text
        x="313"
        y="34"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Analytical Balance
      </text>

      {/* Draft shield */}
      <rect
        x="242"
        y="44"
        width="142"
        height="68"
        rx="4"
        fill="var(--wash)"
        stroke="var(--graph-border)"
        strokeDasharray="4 2"
      />
      {/* Weighing vessel */}
      <rect
        x="288"
        y="68"
        width="50"
        height="36"
        rx="3"
        fill="var(--paper)"
        stroke="var(--legend-tertiary)"
        strokeWidth="1.6"
      />
      {vesselWaterH > 0 && (
        <rect
          x="290"
          y={102 - vesselWaterH}
          width="46"
          height={vesselWaterH}
          rx="1"
          fill="var(--avail-bg)"
        />
      )}
      <text
        x="313"
        y="61"
        textAnchor="middle"
        fontSize="8.5"
        fill="var(--muted)"
      >
        Weighing vessel
      </text>
      {/* Pan */}
      <rect
        x="264"
        y="104"
        width="98"
        height="8"
        rx="2"
        fill="var(--graph-axis)"
      />

      {/* Balance LCD */}
      <rect
        x="230"
        y="122"
        width="166"
        height="42"
        rx="5"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      <text
        x="313"
        y="148"
        textAnchor="middle"
        fontSize="14"
        fontWeight="700"
        fill="var(--ok-ink)"
      >
        {balanceMg.toFixed(1)} mg
      </text>
      <text
        x="313"
        y="181"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="600"
        fill={isTared ? "var(--ok-ink)" : "var(--warn-ink)"}
      >
        {isTared ? "Tared at 0.0 mg" : "Mass on pan — tare next"}
      </text>
      <text
        x="313"
        y="195"
        textAnchor="middle"
        fontSize="8.5"
        fill="var(--muted)"
      >
        Readability: {readabilityMg} mg
      </text>

      {/* Right Top: Water Temperature & Z-Factor */}
      <rect
        x="426"
        y="16"
        width="196"
        height="88"
        rx="8"
        fill={themeFill(balTempState)}
        stroke={adaptiveThemeStroke(balTempState)}
        strokeWidth="1.5"
      />
      <text
        x="524"
        y="34"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Water Temp &amp; Z-Factor
      </text>
      <text
        x="524"
        y="54"
        textAnchor="middle"
        fontSize="13"
        fontWeight="700"
        fill={themeInk(balTempState)}
      >
        {tempC !== null ? `${tempC.toFixed(1)} °C` : "Not measured"}
      </text>
      <rect
        x="442"
        y="63"
        width="164"
        height="21"
        rx="10"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(balTempState)}
        strokeWidth="1.2"
      />
      <text
        x="524"
        y="77"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {zVal !== null ? `Z = ${zVal.toFixed(4)} µL/mg` : "Measure temp for Z"}
      </text>
      <text
        x="524"
        y="97"
        textAnchor="middle"
        fontSize="8.2"
        fill="var(--muted)"
      >
        Tanaka density + air buoyancy
      </text>

      {/* Right Bottom: Replicate Progress */}
      <rect
        x="426"
        y="112"
        width="196"
        height="92"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(repState)}
        strokeWidth="1.5"
      />
      <text
        x="524"
        y="130"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Replicates ({repCount} / {targetReps})
      </text>
      {Array.from({ length: targetReps }, (_, i) => {
        const filled = i < repCount;
        return (
          <rect
            key={i}
            x={438 + i * 17.4}
            y="142"
            width="14.4"
            height="20"
            rx="3"
            fill={filled ? "var(--pine)" : "var(--wash)"}
            stroke={filled ? "var(--ok-ink)" : "var(--graph-border)"}
            strokeWidth="1.1"
          />
        );
      })}
      <text
        x="524"
        y="180"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(repState)}
      >
        {repCount >= targetReps
          ? "10 replicates recorded"
          : repCount > 0
            ? `${targetReps - repCount} more reading(s) needed`
            : "Target: 10 weighed dispenses"}
      </text>
      <text
        x="524"
        y="195"
        textAnchor="middle"
        fontSize="8.5"
        fill="var(--muted)"
      >
        {lastReading
          ? `Latest balance reading: ${lastReading} mg`
          : "Tare before each dispense"}
      </text>
    </>
  );

  return {
    heading: "Gravimetric micropipette & analytical balance schematic",
    caption:
      "Reflects volume setting, tip wetting and liquid load, balance display, temperature-corrected Z-factor once measured, and progress toward 10 replicates.",
    badges,
    svg,
  };
}

/* 4. Decimal Serial-Dilution & Aerobic Plate Count -------------------------- */

export function buildSerialDilutionView(run: BenchRun): SchematicView {
  const clockMap = panelMap(run, "Clock");
  const holdingMin =
    parseFirstNumber(clockMap.get("Minutes since the original dilution")) ??
    run.clock_minutes;
  const holdingOver = holdingMin > 15;
  const holdingState: BadgeState = holdingOver ? "alert" : "ok";

  const bottlesMap = panelMap(run, "Bottles");
  const transferRows = panelRows(run, "Transfers");
  const plateRows = panelRows(run, "Plates");

  const transferDestSet = new Set<string>();
  const transferPairs = new Set<string>();
  for (const [, desc] of transferRows) {
    const match = desc.match(/\b(H|B[1-6])\s*(?:→|->)\s*(B[1-6])\b/);
    if (match) {
      transferDestSet.add(match[2]);
      transferPairs.add(`${match[1]}->${match[2]}`);
    }
  }

  const platesByBottle = new Map<string, number>();
  let samplePlateCount = 0;
  let controlCount = 0;
  let pouredCount = 0;
  let hasDiluentCtrl = false;
  let hasAgarCtrl = false;
  let ctrlContaminated = false;
  let counted = false;

  for (const [, desc] of plateRows) {
    if (!desc.includes("no agar")) {
      pouredCount += 1;
    }
    if (desc.includes("count ")) {
      counted = true;
    }
    if (desc.includes("diluent-control") || desc.includes("agar-control")) {
      controlCount += 1;
      if (desc.includes("diluent-control")) hasDiluentCtrl = true;
      if (desc.includes("agar-control")) hasAgarCtrl = true;
      const countMatch = desc.match(/count\s+(\d+|TNTC)/i);
      if (countMatch && countMatch[1] !== "0") {
        ctrlContaminated = true;
      }
    } else {
      samplePlateCount += 1;
      const bottleMatch = desc.match(/of\s+(H|B[1-6])\b/);
      if (bottleMatch) {
        const b = bottleMatch[1];
        platesByBottle.set(b, (platesByBottle.get(b) ?? 0) + 1);
      }
    }
  }

  const bottleIds = ["H", "B1", "B2", "B3", "B4", "B5", "B6"] as const;
  const bottles = bottleIds.map((id, idx) => {
    const raw = bottlesMap.get(id) ?? "";
    const volMatch = raw.match(/about\s+(\d+(?:\.\d+)?)\s*mL/i);
    const vol = volMatch ? Number(volMatch[1]) : id === "H" ? 450 : 90;
    const transferred =
      id === "H" || raw.includes(", mixed") || transferDestSet.has(id);
    const shaken = raw.includes("last shaken");
    const stoodMatch = raw.match(/last shaken\s+(\d+(?:\.\d+)?)\s*min ago/i);
    const stoodMin = stoodMatch ? Number(stoodMatch[1]) : null;
    const needsReshake = shaken && stoodMin !== null && stoodMin > 3;
    const plateCount = platesByBottle.get(id) ?? 0;
    const plated = plateCount > 0;

    let kind: "plated" | "mixed" | "needsShake" | "blank" = "blank";
    if (plated) {
      kind = "plated";
    } else if (transferred && (!shaken || needsReshake)) {
      kind = "needsShake";
    } else if (transferred) {
      kind = "mixed";
    }

    return {
      id,
      idx,
      vol,
      transferred,
      shaken,
      needsReshake,
      plateCount,
      kind,
    };
  });

  const preparedBlanks = bottles
    .filter((b) => b.id !== "H" && b.transferred)
    .map((b) => b.id);
  const platedBottles = bottles
    .filter((b) => b.plateCount > 0)
    .map((b) => `${b.id} (${b.plateCount}×)`);
  const totalPlates = samplePlateCount + controlCount;

  const badges: StatusBadge[] = [
    {
      label: `Holding Clock: ${holdingMin.toFixed(1)} min (${holdingOver ? "> 15 min!" : "≤ 15 min"})`,
      state: holdingState,
    },
    {
      label: `Prepared Dilutions: ${preparedBlanks.length > 0 ? preparedBlanks.join(", ") : "H only"}`,
      state: preparedBlanks.length > 0 ? "ok" : "neutral",
    },
    {
      label: `Plated Series: ${
        platedBottles.length > 0
          ? `${platedBottles.join(", ")}${controlCount > 0 ? ` + ${controlCount} ctrl` : ""}`
          : "none yet"
      }`,
      state: ctrlContaminated
        ? "alert"
        : samplePlateCount >= 2
          ? "ok"
          : samplePlateCount > 0
            ? "warn"
            : "neutral",
    },
  ];

  const holdingFillW = Math.min(1, Math.max(0, holdingMin / 15)) * 386;

  const svg = (
    <>
      {/* Top: 7-Bottle Serial Dilution Rack */}
      <rect
        x="18"
        y="16"
        width="604"
        height="124"
        rx="8"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1.4"
      />
      <rect
        x="30"
        y="124"
        width="580"
        height="8"
        rx="3"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />

      {/* Transfer arrows between consecutive bottles */}
      {bottles.slice(0, -1).map((b, idx) => {
        const next = bottles[idx + 1];
        const activeArrow =
          transferPairs.has(`${b.id}->${next.id}`) || next.transferred;
        const x1 = 66 + idx * 84 + 10;
        const x2 = 66 + (idx + 1) * 84 - 10;
        return (
          <g key={`${b.id}-${next.id}`}>
            <polyline
              points={`${x1},33 ${x1},24 ${x2},24 ${x2},32`}
              fill="none"
              stroke={activeArrow ? "var(--pine)" : "var(--graph-border)"}
              strokeWidth={activeArrow ? "1.6" : "1.1"}
              strokeDasharray={activeArrow ? undefined : "3 3"}
            />
            {activeArrow && (
              <polygon
                points={`${x2 - 3.5},28 ${x2 + 3.5},28 ${x2},34`}
                fill="var(--pine)"
              />
            )}
          </g>
        );
      })}

      {/* 7 Dilution Bottles */}
      {bottles.map((b) => {
        const cx = 66 + b.idx * 84;
        const fill =
          b.kind === "plated"
            ? "var(--ok-bg)"
            : b.kind === "mixed"
              ? "var(--avail-bg)"
              : b.kind === "needsShake"
                ? "var(--warn-bg)"
                : "var(--wash)";
        const stroke =
          b.kind === "plated"
            ? "var(--pine)"
            : b.kind === "mixed"
              ? "var(--legend-tertiary)"
              : b.kind === "needsShake"
                ? "var(--warn-ink)"
                : "var(--graph-border)";
        const ink =
          b.kind === "plated"
            ? "var(--ok-ink)"
            : b.kind === "mixed"
              ? "var(--avail-ink)"
              : b.kind === "needsShake"
                ? "var(--warn-ink)"
                : "var(--muted)";
        const statusText =
          b.kind === "plated"
            ? `${b.plateCount}× plate`
            : b.kind === "needsShake"
              ? "Shake!"
              : b.kind === "mixed"
                ? "Mixed"
                : "Blank";
        return (
          <g key={b.id}>
            <rect
              x={cx - 11}
              y="34"
              width="22"
              height="7"
              rx="2"
              fill="var(--graph-axis)"
            />
            <rect
              x={cx - 8}
              y="41"
              width="16"
              height="6"
              fill="var(--wash)"
              stroke="var(--graph-axis)"
              strokeWidth="1"
            />
            <rect
              x={cx - 27}
              y="47"
              width="54"
              height="77"
              rx="6"
              fill={fill}
              stroke={stroke}
              strokeWidth={b.kind === "plated" ? "2.2" : "1.5"}
              strokeDasharray={b.kind === "blank" ? "4 2" : undefined}
            />
            <text
              x={cx}
              y="64"
              textAnchor="middle"
              fontSize="11"
              fontWeight="700"
              fill="var(--graph-text)"
            >
              {b.id}
            </text>
            <text
              x={cx}
              y="78"
              textAnchor="middle"
              fontSize="8.8"
              fill="var(--muted)"
            >
              {b.transferred ? `10⁻${SUPERSCRIPTS[b.idx + 1]}` : "90 mL"}
            </text>
            <text
              x={cx}
              y="95"
              textAnchor="middle"
              fontSize="8.5"
              fill="var(--graph-text)"
            >
              {b.vol} mL
            </text>
            <text
              x={cx}
              y="112"
              textAnchor="middle"
              fontSize="8.8"
              fontWeight="700"
              fill={ink}
            >
              {statusText}
            </text>
          </g>
        );
      })}

      {/* Bottom Left: Horizontal Holding-Time Bar */}
      <rect
        x="18"
        y="148"
        width="410"
        height="56"
        rx="7"
        fill={themeFill(holdingState)}
        stroke={adaptiveThemeStroke(holdingState)}
        strokeWidth="1.5"
      />
      <text
        x="30"
        y="165"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Holding-Time Clock (15 min agar window)
      </text>
      <text
        x="416"
        y="165"
        textAnchor="end"
        fontSize="10"
        fontWeight="700"
        fill={themeInk(holdingState)}
      >
        {holdingMin.toFixed(1)} / 15.0 min {holdingOver ? "OVER!" : "OK"}
      </text>
      <rect
        x="30"
        y="174"
        width="386"
        height="14"
        rx="4"
        fill="var(--paper)"
        stroke="var(--graph-border)"
      />
      <rect
        x="30"
        y="174"
        width={holdingFillW}
        height="14"
        rx="4"
        fill={holdingOver ? "var(--legend-secondary)" : "var(--pine)"}
      />
      <text x="30" y="198" fontSize="8" fill="var(--muted)">
        0 min
      </text>
      <text
        x="223"
        y="198"
        textAnchor="middle"
        fontSize="8"
        fill="var(--muted)"
      >
        7.5 min
      </text>
      <text x="416" y="198" textAnchor="end" fontSize="8" fill="var(--muted)">
        15 min limit
      </text>

      {/* Bottom Right: Plates & Controls Summary */}
      <rect
        x="438"
        y="148"
        width="184"
        height="56"
        rx="7"
        fill={ctrlContaminated ? "var(--alert-bg)" : "var(--paper)"}
        stroke={
          ctrlContaminated ? "var(--legend-secondary)" : "var(--graph-border)"
        }
        strokeWidth="1.5"
      />
      <text
        x="450"
        y="165"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Plates: {samplePlateCount} sample · {controlCount} ctrl
      </text>
      <text x="450" y="181" fontSize="9" fill="var(--muted)">
        Agar poured: {pouredCount}/{totalPlates}
      </text>
      <text
        x="450"
        y="196"
        fontSize="8.8"
        fontWeight="700"
        fill={ctrlContaminated ? "var(--alert-ink)" : "var(--ok-ink)"}
      >
        {ctrlContaminated
          ? "Contaminated control!"
          : counted
            ? "Colonies counted"
            : hasDiluentCtrl && hasAgarCtrl
              ? "Both controls ready"
              : "Add diluent & agar ctrls"}
      </text>
    </>
  );

  return {
    heading: "Decimal serial-dilution rack & holding-time schematic",
    caption:
      "Tracks each dilution bottle (H, B1–B6) from visible transfer, shaking, and plating rows alongside the 15-minute BAM holding-time bar.",
    badges,
    svg,
  };
}

/* 5. Hemocytometer Cell Count & Viability ----------------------------------- */

export function buildHemocytometerView(run: BenchRun): SchematicView {
  const prep = panelMap(run, "Preparation");
  const mixedRaw = prep.get("Suspension mixed") ?? "no";
  const isMixed = mixedRaw.toLowerCase() === "yes";
  const mixAttempted = Boolean(latestActionEntry(run.log, "mix_sample"));
  const mixState: BadgeState = isMixed
    ? "ok"
    : mixAttempted
      ? "warn"
      : "neutral";

  const dilRaw = prep.get("Dilution") ?? "not prepared";
  const dilPrepared = dilRaw.toLowerCase() !== "not prepared";
  const ratioMatch = dilRaw.match(/1:(\d+(?:\.\d+)?)/);
  const dilFactor = ratioMatch ? Number(ratioMatch[1]) : null;
  const dilTwofold = dilFactor !== null && Math.abs(dilFactor - 2) < 0.01;
  const dilState: BadgeState = !dilPrepared
    ? "neutral"
    : dilTwofold
      ? "ok"
      : "warn";

  const covRaw = prep.get("Coverslip") ?? "not seated";
  const covSeated = covRaw.toLowerCase() === "seated";
  const covState: BadgeState = covSeated ? "ok" : "neutral";

  const loadedRaw = prep.get("Chambers loaded") ?? "none";
  const loadedList =
    loadedRaw.toLowerCase() === "none"
      ? []
      : loadedRaw
          .split(",")
          .map((s) => s.trim().toUpperCase())
          .filter(Boolean);
  const hasA = loadedList.includes("A");
  const hasB = loadedList.includes("B");
  const loadedState: BadgeState =
    hasA && hasB ? "ok" : loadedList.length > 0 ? "warn" : "neutral";

  const activeFieldPanel = run.panels.find((p) =>
    p.title.startsWith("Microscope field: chamber "),
  );
  const activeChamberMatch = activeFieldPanel?.title.match(/chamber\s+([AB])/i);
  const activeChamber = activeChamberMatch
    ? activeChamberMatch[1].toUpperCase()
    : null;

  type ChamberTally = { unstained: number; stained: number };
  const tallies = new Map<string, ChamberTally>();
  for (const [label, val] of panelRows(run, "Recorded chamber tallies")) {
    const chMatch = label.match(/Chamber\s+([AB])/i);
    const numMatch = val.match(/(\d+)\s+unstained;\s*(\d+)\s+stained/i);
    if (chMatch && numMatch) {
      tallies.set(chMatch[1].toUpperCase(), {
        unstained: Number(numMatch[1]),
        stained: Number(numMatch[2]),
      });
    }
  }
  for (const entry of run.log) {
    if (entry.name !== "record_tally") continue;
    for (const ev of entry.events) {
      const m = ev.text.match(
        /Chamber\s+([AB]):\s*(\d+)\s+unstained\s+and\s+(\d+)\s+stained/i,
      );
      if (m) {
        tallies.set(m[1].toUpperCase(), {
          unstained: Number(m[2]),
          stained: Number(m[3]),
        });
      }
    }
  }

  const tallyA = tallies.get("A");
  const tallyB = tallies.get("B");
  const stateA: BadgeState = tallyA ? "ok" : hasA ? "warn" : "neutral";
  const stateB: BadgeState = tallyB ? "ok" : hasB ? "warn" : "neutral";

  const stages: {
    step: string;
    status: string;
    state: BadgeState;
    y: number;
  }[] = [
    {
      step: "1. Suspension mixed",
      status: isMixed ? "Yes (≥ 5 s)" : mixAttempted ? "Too brief" : "No",
      state: mixState,
      y: 46,
    },
    {
      step: "2. Dilution",
      status: dilPrepared
        ? dilFactor !== null
          ? `1:${dilFactor} trypan blue`
          : "Prepared"
        : "Not prepared",
      state: dilState,
      y: 86,
    },
    {
      step: "3. Coverslip",
      status: covSeated ? "Seated (0.1 mm)" : "Not seated",
      state: covState,
      y: 126,
    },
    {
      step: "4. Chambers loaded",
      status: loadedList.length > 0 ? loadedList.join(" & ") : "None",
      state: loadedState,
      y: 166,
    },
  ];

  const badges: StatusBadge[] = [
    {
      label: `Mixing: ${isMixed ? "yes" : mixAttempted ? "insufficient" : "no"}`,
      state: mixState,
    },
    {
      label: `Dilution: ${dilPrepared ? (dilFactor !== null ? `1:${dilFactor}` : "prepared") : "not prepared"}`,
      state: dilState,
    },
    { label: `Coverslip: ${covRaw}`, state: covState },
    {
      label: `Chambers Loaded: ${loadedList.length > 0 ? loadedList.join(", ") : "none"}`,
      state: loadedState,
    },
  ];

  const corners: [number, number][] = [
    [0, 0],
    [2, 0],
    [0, 2],
    [2, 2],
  ];

  const svg = (
    <>
      {/* Left: 4-Stage Preparation Flow */}
      <rect
        x="18"
        y="16"
        width="324"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1.4"
      />
      <text
        x="32"
        y="35"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        4-Stage Sample Preparation
      </text>

      {stages.map((st, idx) => (
        <g key={st.step}>
          <rect
            x="30"
            y={st.y}
            width="300"
            height="30"
            rx="5"
            fill={themeFill(st.state)}
            stroke={adaptiveThemeStroke(st.state)}
            strokeWidth="1.4"
          />
          <text
            x="42"
            y={st.y + 19}
            fontSize="10"
            fontWeight="700"
            fill="var(--graph-text)"
          >
            {st.step}
          </text>
          <text
            x="318"
            y={st.y + 19}
            textAnchor="end"
            fontSize="9.5"
            fontWeight="700"
            fill={themeInk(st.state)}
          >
            {st.status}
          </text>
          {idx < stages.length - 1 && (
            <>
              <line
                x1="48"
                y1={st.y + 30}
                x2="48"
                y2={st.y + 39}
                stroke={
                  st.state === "ok" ? "var(--pine)" : "var(--graph-border)"
                }
                strokeWidth="1.5"
              />
              <polygon
                points={`44.5,${st.y + 36} 51.5,${st.y + 36} 48,${st.y + 41}`}
                fill={st.state === "ok" ? "var(--pine)" : "var(--graph-border)"}
              />
            </>
          )}
        </g>
      ))}

      {/* Right: Improved Neubauer Counting Grid & Chamber Readiness */}
      <rect
        x="354"
        y="16"
        width="268"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(loadedState)}
        strokeWidth="1.5"
      />
      <text
        x="488"
        y="34"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Improved Neubauer Grid (0.1 mm)
      </text>

      {/* 3x3 Neubauer Grid at x=370..484, y=46..160 (cellSize=38) */}
      <rect
        x="370"
        y="46"
        width="114"
        height="114"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
        strokeWidth="1"
      />
      {[1, 2].map((i) => (
        <g key={i}>
          <line
            x1={370 + i * 38}
            y1="46"
            x2={370 + i * 38}
            y2="160"
            stroke="var(--graph-border)"
            strokeWidth="1"
          />
          <line
            x1="370"
            y1={46 + i * 38}
            x2="484"
            y2={46 + i * 38}
            stroke="var(--graph-border)"
            strokeWidth="1"
          />
        </g>
      ))}

      {/* 4 Highlighted Corner Counting Squares with 4x4 subgrid */}
      {corners.map(([col, row]) => {
        const gx = 370 + col * 38;
        const gy = 46 + row * 38;
        return (
          <g key={`${col}-${row}`}>
            <rect
              x={gx}
              y={gy}
              width="38"
              height="38"
              fill={loadedList.length > 0 ? "var(--ok-bg)" : "var(--wash)"}
              stroke="var(--graph-axis)"
              strokeWidth="1.1"
            />
            {[1, 2, 3].map((k) => (
              <g key={k}>
                <line
                  x1={gx + k * 9.5}
                  y1={gy}
                  x2={gx + k * 9.5}
                  y2={gy + 38}
                  stroke="var(--graph-grid)"
                  strokeWidth="0.6"
                />
                <line
                  x1={gx}
                  y1={gy + k * 9.5}
                  x2={gx + 38}
                  y2={gy + k * 9.5}
                  stroke="var(--graph-grid)"
                  strokeWidth="0.6"
                />
              </g>
            ))}
          </g>
        );
      })}

      {/* Center square label */}
      <text
        x="427"
        y="107"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="600"
        fill="var(--muted)"
      >
        1 mm²
      </text>

      {/* Top/Left Inclusion & Bottom/Right Exclusion border cues */}
      <polyline
        points="370,160 370,46 484,46"
        fill="none"
        stroke="var(--pine)"
        strokeWidth="2.4"
      />
      <polyline
        points="484,46 484,160 370,160"
        fill="none"
        stroke="var(--legend-secondary)"
        strokeWidth="2"
        strokeDasharray="4 2"
      />
      <text
        x="370"
        y="177"
        fontSize="8.5"
        fontWeight="700"
        fill="var(--ok-ink)"
      >
        Solid T/L: include
      </text>
      <text
        x="370"
        y="191"
        fontSize="8.5"
        fontWeight="700"
        fill="var(--alert-ink)"
      >
        Dashed B/R: exclude
      </text>

      {/* Chamber A & B cards */}
      <rect
        x="496"
        y="46"
        width="114"
        height="68"
        rx="6"
        fill={themeFill(stateA)}
        stroke={adaptiveThemeStroke(stateA)}
        strokeWidth={activeChamber === "A" ? "2.2" : "1.4"}
      />
      <text
        x="553"
        y="64"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Chamber A{activeChamber === "A" ? " ★" : ""}
      </text>
      <text
        x="553"
        y="81"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(stateA)}
      >
        {tallyA ? "Counted" : hasA ? "Loaded" : "Empty"}
      </text>
      <text
        x="553"
        y="99"
        textAnchor="middle"
        fontSize="8.8"
        fill="var(--muted)"
      >
        {tallyA
          ? `${tallyA.unstained} live / ${tallyA.stained} blue`
          : "0.0001 mL"}
      </text>

      <rect
        x="496"
        y="122"
        width="114"
        height="68"
        rx="6"
        fill={themeFill(stateB)}
        stroke={adaptiveThemeStroke(stateB)}
        strokeWidth={activeChamber === "B" ? "2.2" : "1.4"}
      />
      <text
        x="553"
        y="140"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Chamber B{activeChamber === "B" ? " ★" : ""}
      </text>
      <text
        x="553"
        y="157"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(stateB)}
      >
        {tallyB ? "Counted" : hasB ? "Loaded" : "Empty"}
      </text>
      <text
        x="553"
        y="175"
        textAnchor="middle"
        fontSize="8.8"
        fill="var(--muted)"
      >
        {tallyB
          ? `${tallyB.unstained} live / ${tallyB.stained} blue`
          : "0.0001 mL"}
      </text>
    </>
  );

  return {
    heading: "Hemocytometer preparation & Neubauer chamber schematic",
    caption:
      "Tracks the four-stage suspension and capillary-loading sequence alongside the 4-corner Neubauer grid boundary rule and recorded chamber tallies.",
    badges,
    svg,
  };
}

/* 6. Synthetic hPSC Maintenance Governance & QC Pipeline -------------------- */

function formatCategoricalQc(val: string | undefined): string {
  if (!val) return "pending";
  if (val === "not_detected") return "not detected";
  if (val === "detected") return "DETECTED!";
  if (val === "not_requested") return "not requested";
  if (val === "consistent_not_functional_proof")
    return "consistent (not proof)";
  return val.replace(/_/g, " ");
}

export function buildHpscMaintenanceView(run: BenchRun): SchematicView {
  const intake = panelMap(run, "Intake and permissions");
  const quarantineRaw = intake.get("Quarantine") ?? "quarantined";
  const quarantineReleased = quarantineRaw.toLowerCase().includes("released");
  const consentRaw = intake.get("Consent/transfer review") ?? "required";
  const consentRecorded = consentRaw.toLowerCase() === "recorded";
  const intakeQcRaw = intake.get("Intake QC") ?? "required";
  const intakeQcRecorded = intakeQcRaw.toLowerCase() === "recorded";

  const intakeQcPanel = panelMap(run, "Intake categorical QC");
  const mycoIntake = intakeQcPanel.get("Mycoplasma");
  const intakeMycoPositive = mycoIntake === "detected";
  const intakeIncomplete =
    intakeQcPanel.size > 0 &&
    Array.from(intakeQcPanel.values()).some((v) => v === "not_requested");

  const quarantineHold =
    (run.finished && !quarantineReleased) ||
    run.log.some((entry) =>
      entry.events.some(
        (ev) =>
          ev.kind === "consequence" &&
          ev.text.toLowerCase().includes("quarantine"),
      ),
    );

  const culturePanel = panelMap(run, "Synthetic culture observations");
  const dayRaw = culturePanel.get("Maintenance day");
  const densityRaw =
    culturePanel.get("Current displayed density") ??
    culturePanel.get("Last displayed density");
  const densityNum = parseFirstNumber(densityRaw);
  const diffRaw =
    culturePanel.get("Current displayed differentiated area") ??
    culturePanel.get("Last displayed differentiated area");
  const feedRaw = culturePanel.get("Complete medium change");
  const dispositionRaw = culturePanel.get("Disposition");
  const patternRaw = culturePanel.get("Observable pattern");
  const passageSelected =
    (culturePanel.get("Passage selected") ?? "").toLowerCase() === "true";
  const hasMatrixPattern = Boolean(patternRaw);

  const coatingPanel = panelMap(run, "Destination matrix and harvest panel");
  const passagePanel = panelMap(run, "Clump passage");
  const periodicQcPanel = panelMap(run, "Periodic categorical QC");
  const recordPanel = panelMap(run, "Synthetic maintenance record");

  const consentState: BadgeState =
    consentRecorded && quarantineHold && !intakeQcRecorded
      ? "alert"
      : consentRecorded
        ? "ok"
        : "warn";

  const quarantineState: BadgeState = quarantineReleased
    ? "ok"
    : quarantineHold
      ? "alert"
      : "warn";

  const intakeQcState: BadgeState = !intakeQcRecorded
    ? "neutral"
    : intakeMycoPositive || intakeIncomplete
      ? "alert"
      : "ok";

  const cultureState: BadgeState = !quarantineReleased
    ? "neutral"
    : hasMatrixPattern || feedRaw === "False"
      ? "warn"
      : culturePanel.size > 0
        ? "ok"
        : "neutral";

  const passageMethod = passagePanel.get("method") ?? "";
  let dispLabel = "Pending";
  let dispState: BadgeState = "neutral";
  if (quarantineHold) {
    dispLabel = "Quarantined";
    dispState = "alert";
  } else if (recordPanel.size > 0 || (run.finished && quarantineReleased)) {
    dispLabel = "Recorded";
    dispState = "ok";
  } else if (periodicQcPanel.size > 0) {
    dispLabel = "Periodic QC";
    dispState = "ok";
  } else if (passagePanel.size > 0) {
    dispLabel = passageMethod === "single_cells" ? "Single-cell!" : "Passaged";
    dispState = passageMethod === "single_cells" ? "warn" : "ok";
  } else if (coatingPanel.size > 0) {
    dispLabel = "Coated";
    dispState = "ok";
  } else if (passageSelected || dispositionRaw === "passage_now") {
    dispLabel = "Passage now";
    dispState = "ok";
  } else if (dispositionRaw === "continue_maintenance") {
    dispLabel = "Continue";
    dispState = "ok";
  }

  const pipelineStages: {
    num: string;
    title: string;
    status: string;
    sub: string;
    state: BadgeState;
    x: number;
  }[] = [
    {
      num: "STAGE 1",
      title: "Intake & Consent",
      status:
        consentRecorded && quarantineHold && !intakeQcRecorded
          ? "Blocked"
          : consentRecorded
            ? "Recorded"
            : "Required",
      sub: "MTA & scope",
      state: consentState,
      x: 20,
    },
    {
      num: "STAGE 2",
      title: "Quarantine",
      status: quarantineReleased
        ? "Released"
        : quarantineHold
          ? "HOLD"
          : "Active",
      sub: "Action gate",
      state: quarantineState,
      x: 143,
    },
    {
      num: "STAGE 3",
      title: "Intake QC",
      status: !intakeQcRecorded
        ? "Required"
        : intakeMycoPositive
          ? "Myco +!"
          : intakeIncomplete
            ? "Incomplete"
            : "4/4 Clear",
      sub: "4-assay bundle",
      state: intakeQcState,
      x: 266,
    },
    {
      num: "STAGE 4",
      title: "Culture & Colony",
      status: !quarantineReleased
        ? "Locked"
        : hasMatrixPattern
          ? `Day ${dayRaw ?? "2"} Alert`
          : `Day ${dayRaw ?? "1"}`,
      sub:
        quarantineReleased && densityRaw
          ? `Density ${densityRaw}`
          : "3-day checks",
      state: cultureState,
      x: 389,
    },
    {
      num: "STAGE 5",
      title: "Disposition",
      status: dispLabel,
      sub: recordPanel.size > 0 ? "Trace saved" : "Passage & QC",
      state: dispState,
      x: 512,
    },
  ];

  const cultureBadgeText = !quarantineReleased
    ? "gated (quarantine)"
    : recordPanel.size > 0
      ? "maintenance recorded"
      : passagePanel.size > 0
        ? `passaged (${(passageMethod || "clumps").replace(/_/g, " ")})`
        : `Day ${dayRaw ?? "1"}${densityRaw ? ` · ${densityRaw}` : ""}${hasMatrixPattern ? " · matrix alert" : ""}`;

  const badges: StatusBadge[] = [
    {
      label: `Quarantine: ${quarantineReleased ? "released" : quarantineHold ? "HOLD" : "quarantined"}`,
      state: quarantineState,
    },
    {
      label: `Consent/Transfer: ${
        consentRecorded && quarantineHold && !intakeQcRecorded
          ? "blocked"
          : consentRaw
      }`,
      state: consentState,
    },
    {
      label: `Intake QC: ${
        !intakeQcRecorded
          ? "required"
          : intakeMycoPositive
            ? "mycoplasma detected!"
            : intakeIncomplete
              ? "incomplete bundle"
              : "4/4 cleared"
      }`,
      state: intakeQcState,
    },
    {
      label: `Culture Status: ${cultureBadgeText}`,
      state: cultureState,
    },
  ];

  const passageSummary =
    passagePanel.size > 0
      ? `${passagePanel.get("well_count") ?? "?"}w × ${passagePanel.get("clumps_per_well") ?? "?"} (${(passageMethod || "clumps").replace(/_/g, " ")})`
      : "pending";
  const feedShort =
    feedRaw === "True" ? "yes" : feedRaw === "False" ? "MISSED" : "pending";
  const densityBarW =
    densityNum !== null ? Math.min(1, Math.max(0, densityNum / 100)) * 172 : 0;

  const svg = (
    <>
      {/* Top 5-stage governance & QC pipeline */}
      {pipelineStages.map((st, idx) => (
        <g key={st.num}>
          <rect
            x={st.x}
            y="16"
            width="108"
            height="74"
            rx="7"
            fill={themeFill(st.state)}
            stroke={adaptiveThemeStroke(st.state)}
            strokeWidth="1.5"
          />
          <text
            x={st.x + 54}
            y="32"
            textAnchor="middle"
            fontSize="8"
            fontWeight="700"
            fill="var(--muted)"
          >
            {st.num}
          </text>
          <text
            x={st.x + 54}
            y="47"
            textAnchor="middle"
            fontSize="9.5"
            fontWeight="700"
            fill="var(--graph-text)"
          >
            {st.title}
          </text>
          <text
            x={st.x + 54}
            y="64"
            textAnchor="middle"
            fontSize="9.5"
            fontWeight="700"
            fill={themeInk(st.state)}
          >
            {st.status}
          </text>
          <text
            x={st.x + 54}
            y="80"
            textAnchor="middle"
            fontSize="8.2"
            fill="var(--muted)"
          >
            {st.sub}
          </text>
          {idx < pipelineStages.length - 1 && (
            <>
              <line
                x1={st.x + 108}
                y1="53"
                x2={st.x + 121}
                y2="53"
                stroke={
                  st.state === "ok"
                    ? "var(--pine)"
                    : st.state === "alert"
                      ? "var(--legend-secondary)"
                      : "var(--graph-border)"
                }
                strokeWidth="1.6"
              />
              <polygon
                points={`${st.x + 117},49.5 ${st.x + 117},56.5 ${st.x + 123},53`}
                fill={
                  st.state === "ok"
                    ? "var(--pine)"
                    : st.state === "alert"
                      ? "var(--legend-secondary)"
                      : "var(--graph-border)"
                }
              />
            </>
          )}
        </g>
      ))}

      {/* Bottom Left: Intake Categorical QC */}
      <rect
        x="20"
        y="102"
        width="192"
        height="100"
        rx="7"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(intakeQcState)}
        strokeWidth="1.4"
      />
      <text
        x="30"
        y="119"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Intake Categorical QC
      </text>
      <text
        x="30"
        y="136"
        fontSize="8.8"
        fontWeight={intakeMycoPositive ? "700" : "400"}
        fill={intakeMycoPositive ? "var(--alert-ink)" : "var(--graph-text)"}
      >
        Mycoplasma: {formatCategoricalQc(intakeQcPanel.get("Mycoplasma"))}
      </text>
      <text x="30" y="151" fontSize="8.8" fill="var(--graph-text)">
        STR identity: {formatCategoricalQc(intakeQcPanel.get("STR identity"))}
      </text>
      <text x="30" y="166" fontSize="8.8" fill="var(--graph-text)">
        Karyotype: {formatCategoricalQc(intakeQcPanel.get("Karyotype"))}
      </text>
      <text x="30" y="181" fontSize="8.8" fill="var(--graph-text)">
        Markers:{" "}
        {truncate(
          formatCategoricalQc(intakeQcPanel.get("Undifferentiated markers")),
          22,
        )}
      </text>
      <text x="30" y="195" fontSize="8" fill="var(--muted)">
        Only requested assays show results
      </text>

      {/* Bottom Center: Culture & Colony Monitor */}
      <rect
        x="224"
        y="102"
        width="192"
        height="100"
        rx="7"
        fill={quarantineReleased ? "var(--paper)" : "var(--wash)"}
        stroke={adaptiveThemeStroke(cultureState)}
        strokeWidth="1.4"
      />
      <text
        x="234"
        y="119"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Culture &amp; Colony Monitor
      </text>
      {quarantineReleased ? (
        <>
          <text x="234" y="135" fontSize="8.8" fill="var(--graph-text)">
            Day {dayRaw ?? "1"} · Density: {densityRaw ?? "—"}
          </text>
          {/* Density gauge bar with 70-85% synthetic target window */}
          <rect
            x="234"
            y="142"
            width="172"
            height="12"
            rx="3"
            fill="var(--wash)"
            stroke="var(--graph-border)"
          />
          <rect
            x="354.4"
            y="143"
            width="25.8"
            height="10"
            fill="var(--pine-soft)"
          />
          {densityNum !== null && (
            <rect
              x="234"
              y="142"
              width={densityBarW}
              height="12"
              rx="3"
              fill={hasMatrixPattern ? "var(--warn-ink)" : "var(--pine)"}
            />
          )}
          <text x="234" y="169" fontSize="8.8" fill="var(--graph-text)">
            Diff area: {diffRaw ?? "—"} · Feed: {feedShort}
          </text>
          <text
            x="234"
            y="184"
            fontSize="8.8"
            fontWeight="700"
            fill={hasMatrixPattern ? "var(--alert-ink)" : "var(--muted)"}
          >
            {hasMatrixPattern
              ? "Recurrent diff — check matrix!"
              : `Disposition: ${(dispositionRaw ?? "pending").replace(/_/g, " ")}`}
          </text>
          <text x="234" y="196" fontSize="8" fill="var(--muted)">
            Shaded band = 70–85% target window
          </text>
        </>
      ) : (
        <>
          <text
            x="234"
            y="148"
            fontSize="9.5"
            fontWeight="700"
            fill={themeInk(quarantineState)}
          >
            {quarantineHold
              ? "Held in terminal quarantine"
              : "Gated until quarantine release"}
          </text>
          <text x="234" y="166" fontSize="8.8" fill="var(--muted)">
            Complete consent &amp; 4/4 intake QC
          </text>
          <text x="234" y="185" fontSize="8" fill="var(--muted)">
            Synthetic teaching line · no donor data
          </text>
        </>
      )}

      {/* Bottom Right: Passage, Periodic QC & Traceability */}
      <rect
        x="428"
        y="102"
        width="192"
        height="100"
        rx="7"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(dispState)}
        strokeWidth="1.4"
      />
      <text
        x="438"
        y="119"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Passage &amp; Traceability
      </text>
      <text x="438" y="136" fontSize="8.8" fill="var(--graph-text)">
        Matrix coating: {coatingPanel.size > 0 ? "recorded" : "pending"}
      </text>
      <text x="438" y="151" fontSize="8.8" fill="var(--graph-text)">
        Clump passage: {truncate(passageSummary, 20)}
      </text>
      <text x="438" y="166" fontSize="8.8" fill="var(--graph-text)">
        Periodic QC: {periodicQcPanel.size > 0 ? "recorded" : "pending"}
      </text>
      <text x="438" y="181" fontSize="8.8" fill="var(--graph-text)">
        Record:{" "}
        {recordPanel.size > 0
          ? (recordPanel.get("line_alias") ?? "recorded")
          : "pending"}
      </text>
      <text x="438" y="195" fontSize="8" fill="var(--muted)">
        Formative only · non-qualifying
      </text>
    </>
  );

  return {
    heading:
      "Synthetic hPSC intake, quarantine & maintenance pipeline schematic",
    caption:
      "Mirrors visible consent, quarantine gate, categorical intake/periodic QC, daily morphology and feeding panels, and clump-passage traceability only.",
    badges,
    svg,
  };
}
