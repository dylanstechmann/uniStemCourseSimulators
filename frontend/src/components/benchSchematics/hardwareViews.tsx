import type { BenchRun } from "../../types";
import {
  adaptiveThemeStroke,
  latestActionEntry,
  panelMap,
  panelRows,
  parseFirstNumber,
  themeFill,
  themeInk,
  type BadgeState,
  type StatusBadge,
} from "./shared";

/* 1. Synthetic Radiation-Shielding & Door-Interlock Audit ------------------- */

export function buildShieldingView(run: BenchRun) {
  const bay = panelMap(run, "Synthetic test-bay status");
  const meterRaw = bay.get("Active survey meter") ?? "primary (unverified)";
  const meterVerified = meterRaw.includes("check-source verified");
  const bgLogged = bay.get("Ambient background logged") === "yes";
  const interlockRaw = bay.get("Door interlock test") ?? "not tested";
  const interlockState: BadgeState = interlockRaw.startsWith("PASS")
    ? "ok"
    : interlockRaw.startsWith("FAIL")
      ? "alert"
      : "neutral";
  const shutterOpen = bay.get("Synthetic test shutter") === "TEST-OPEN";
  const lockedOut = (bay.get("Bay lock-out tag") ?? "").startsWith("APPLIED");
  const limit =
    parseFirstNumber(bay.get("Boundary rate limit (synthetic)")) ?? 2;

  const surveyMap = new Map<string, { raw: string; rate: number | null }>();
  for (const [station, val] of panelRows(
    run,
    "Active-shutter boundary survey",
  )) {
    surveyMap.set(station, { raw: val, rate: parseFirstNumber(val) });
  }

  const stations: {
    id: string;
    label: string;
    x: number;
    y: number;
  }[] = [
    { id: "north-wall", label: "North wall", x: 250, y: 20 },
    { id: "east-seam", label: "East seam", x: 430, y: 92 },
    { id: "viewing-port", label: "Viewing port", x: 250, y: 172 },
    { id: "control-desk", label: "Control desk", x: 495, y: 162 },
  ];

  const badges: StatusBadge[] = [
    {
      label: `Meter: ${meterRaw}`,
      state: meterVerified ? "ok" : "warn",
    },
    {
      label: `Interlock: ${interlockRaw.startsWith("PASS") ? "PASS" : interlockRaw.startsWith("FAIL") ? "FAIL" : "untested"}`,
      state: interlockState,
    },
    {
      label: `Shutter: ${shutterOpen ? "TEST-OPEN" : "CLOSED"}`,
      state: shutterOpen ? "warn" : "ok",
    },
    {
      label: lockedOut ? "Lock-out: APPLIED" : "Lock-out: not applied",
      state: lockedOut ? "ok" : "neutral",
    },
  ];

  const svg = (
    <>
      {/* Shielded bay walls */}
      <rect
        x="150"
        y="52"
        width="255"
        height="112"
        rx="4"
        fill="var(--wash)"
        stroke="var(--graph-axis)"
        strokeWidth="6"
      />
      <text
        x="277"
        y="74"
        textAnchor="middle"
        fontSize="12"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Synthetic shielded test bay
      </text>

      {/* Source housing & shutter */}
      <rect
        x="215"
        y="90"
        width="72"
        height="40"
        rx="4"
        fill="var(--paper)"
        stroke="var(--graph-axis)"
        strokeWidth="1.5"
      />
      <text
        x="251"
        y="108"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Synthetic
      </text>
      <text
        x="251"
        y="121"
        textAnchor="middle"
        fontSize="10"
        fill="var(--graph-text)"
      >
        source
      </text>

      {/* Shutter gate */}
      {shutterOpen ? (
        <>
          <polygon
            points="287,98 398,74 398,146 287,122"
            fill="var(--warn-bg)"
            stroke="var(--warn-ink)"
            strokeWidth="1.4"
            strokeDasharray="5 3"
          />
          <text
            x="345"
            y="114"
            textAnchor="middle"
            fontSize="11"
            fontWeight="700"
            fill="var(--warn-ink)"
          >
            TEST-OPEN
          </text>
        </>
      ) : (
        <>
          <rect
            x="287"
            y="92"
            width="12"
            height="36"
            fill="var(--pine)"
            stroke="var(--ok-ink)"
          />
          <text
            x="344"
            y="114"
            textAnchor="middle"
            fontSize="11"
            fontWeight="700"
            fill="var(--ok-ink)"
          >
            Shutter CLOSED
          </text>
        </>
      )}

      {/* Entry door + interlock latch */}
      <rect
        x="142"
        y="92"
        width="16"
        height="40"
        fill={themeFill(interlockState)}
        stroke={adaptiveThemeStroke(interlockState)}
        strokeWidth="2"
      />
      <rect
        x="18"
        y="76"
        width="114"
        height="68"
        rx="6"
        fill={themeFill(interlockState)}
        stroke={adaptiveThemeStroke(interlockState)}
        strokeWidth="1.5"
      />
      <text
        x="75"
        y="97"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Door interlock
      </text>
      <text
        x="75"
        y="115"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill={themeInk(interlockState)}
      >
        {interlockState === "ok"
          ? "PASS (trips)"
          : interlockState === "alert"
            ? "FAIL (active!)"
            : "Not tested"}
      </text>
      <text
        x="75"
        y="132"
        textAnchor="middle"
        fontSize="10"
        fill="var(--muted)"
      >
        {bgLogged ? "Background logged" : "Background pending"}
      </text>

      {/* Lock-out tag card */}
      <rect
        x="18"
        y="160"
        width="114"
        height="42"
        rx="6"
        fill={lockedOut ? "var(--ok-bg)" : "var(--wash)"}
        stroke={lockedOut ? "var(--pine)" : "var(--graph-border)"}
        strokeWidth="1.5"
      />
      <text
        x="75"
        y="179"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Bay lock-out tag
      </text>
      <text
        x="75"
        y="194"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill={lockedOut ? "var(--ok-ink)" : "var(--muted)"}
      >
        {lockedOut ? "APPLIED" : "Not applied"}
      </text>

      {/* 4 Perimeter survey stations */}
      {stations.map((st) => {
        const info = surveyMap.get(st.id);
        const overLimit =
          info?.rate !== null && info?.rate !== undefined && info.rate > limit;
        const stState: BadgeState = !info
          ? "neutral"
          : overLimit
            ? "alert"
            : "ok";
        return (
          <g key={st.id}>
            <rect
              x={st.x}
              y={st.y}
              width="126"
              height="36"
              rx="6"
              fill={themeFill(stState)}
              stroke={adaptiveThemeStroke(stState)}
              strokeWidth={overLimit ? "2.2" : "1.4"}
              strokeDasharray={info ? undefined : "4 3"}
            />
            <text
              x={st.x + 63}
              y={st.y + 15}
              textAnchor="middle"
              fontSize="10.5"
              fontWeight="700"
              fill="var(--graph-text)"
            >
              {st.label}
            </text>
            <text
              x={st.x + 63}
              y={st.y + 29}
              textAnchor="middle"
              fontSize="10"
              fontWeight="600"
              fill={themeInk(stState)}
            >
              {info && info.rate !== null
                ? `${info.rate.toFixed(3)} u/h${overLimit ? " HIGH!" : ""}`
                : "Not surveyed"}
            </text>
          </g>
        );
      })}

      {/* Limit key */}
      <text
        x="495"
        y="40"
        fontSize="10.5"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        Limit: ≤ {limit} units/h
      </text>
      <text x="495" y="56" fontSize="10" fill="var(--muted)">
        Meter: {meterRaw.split(" ")[0]}
      </text>
    </>
  );

  return {
    heading: "Synthetic test-bay & perimeter survey schematic",
    caption:
      "Displays door-interlock test result, shutter position, lock-out tag, and surveyed boundary stations relative to the synthetic limit.",
    badges,
    svg,
  };
}

/* 2. Electronic Bench Power-Supply & Op-Amp Triage -------------------------- */

export function buildOpAmpView(run: BenchRun) {
  const bench = panelMap(run, "Synthetic electronics bench");
  const limitRaw = bench.get("Bench PSU current limit") ?? "500 mA";
  const limitMa = parseFirstNumber(limitRaw) ?? 500;
  const limitConfigured = limitRaw.includes("configured");
  const railsOn = bench.get("Dual ±12 V rails") === "ENABLED";
  const sineOn = bench.get("1 kHz test sine (100 mVpk)") === "ACTIVE";
  const dcProbed = bench.get("DC output offset probed") === "yes";
  const scopeMeasured = bench.get("Oscilloscope output probed") === "yes";

  const powerEntry = latestActionEntry(run.log, "enable_power_rails");
  const iqEntry = latestActionEntry(run.log, "measure_quiescent_current");
  const dcEntry = latestActionEntry(run.log, "probe_dc_offset");
  const scopeEntry = latestActionEntry(run.log, "measure_scope_output");

  const powerText = powerEntry?.events.map((e) => e.text).join(" ") ?? "";
  const iqText = iqEntry?.events.map((e) => e.text).join(" ") ?? "";
  const dcText = dcEntry?.events.map((e) => e.text).join(" ") ?? "";
  const scopeEvent = scopeEntry?.events.find((e) => e.kind === "readout");
  const scopeText = scopeEvent?.text ?? "";

  const ccClamp =
    railsOn &&
    (powerText.includes("constant-current (CC)") ||
      powerText.includes("overheated") ||
      iqText.includes("CC clamp"));
  const psuState: BadgeState = !railsOn ? "neutral" : ccClamp ? "alert" : "ok";

  let waveKind: "standby" | "clean" | "ringing" | "saturated" | "flat" =
    "standby";
  let waveLabel = "Probe scope to view trace";
  if (scopeMeasured && scopeText) {
    const ringingMhz = scopeEvent?.data?.ringing_mhz;
    if (
      typeof ringingMhz === "number" ||
      scopeText.includes("sustained high-frequency ringing")
    ) {
      waveKind = "ringing";
      waveLabel =
        typeof ringingMhz === "number"
          ? `${ringingMhz} MHz HF ringing!`
          : "2.4 MHz HF ringing!";
    } else if (scopeText.includes("pegged") || scopeText.includes("rail")) {
      waveKind = "saturated";
      waveLabel = "Pegged near ±11.4 V rail";
    } else if (scopeText.includes("clean 1 kHz sine")) {
      waveKind = "clean";
      const gainVal = scopeEvent?.data?.gain;
      waveLabel =
        typeof gainVal === "number"
          ? `Clean 1 kHz (gain ${gainVal.toFixed(2)}×)`
          : "Clean 1 kHz sine";
    } else {
      waveKind = "flat";
      waveLabel = "Flat 0.0 V output";
    }
  }

  const iqVal = iqEntry?.events.find((e) => e.kind === "readout")?.data?.iq_ma;
  const dcVal = dcEntry?.events.find((e) => e.kind === "readout")?.data?.vdc_v;

  // Generate SVG polyline for scope screen (box x=435..615, y=44..152, center y=98)
  const tracePts: string[] = [];
  const x0 = 442;
  const w = 166;
  const yc = 98;
  for (let i = 0; i <= 80; i += 1) {
    const u = i / 80;
    const x = x0 + u * w;
    let y = yc;
    if (waveKind === "clean") {
      y = yc - 32 * Math.sin(u * 4 * Math.PI);
    } else if (waveKind === "ringing") {
      y = yc - 14 * Math.sin(u * 4 * Math.PI) - 26 * Math.sin(u * 38 * Math.PI);
    } else if (waveKind === "saturated") {
      y = yc - 40;
    }
    tracePts.push(`${x.toFixed(1)},${y.toFixed(1)}`);
  }

  const scopeState: BadgeState =
    waveKind === "clean"
      ? "ok"
      : waveKind === "ringing" || waveKind === "saturated"
        ? "alert"
        : "neutral";

  const badges: StatusBadge[] = [
    {
      label: `PSU limit: ${limitMa} mA (${limitConfigured ? "set" : "default"})`,
      state: limitConfigured && limitMa <= 35 ? "ok" : "warn",
    },
    {
      label: `Rails: ${!railsOn ? "OFF" : ccClamp ? "CC CLAMP / FAULT" : "±12 V CV"}`,
      state: psuState,
    },
    {
      label: `1 kHz sine: ${sineOn ? "ACTIVE" : "OFF"}`,
      state: sineOn ? "ok" : "neutral",
    },
    {
      label: `Scope: ${waveLabel}`,
      state: scopeState,
    },
  ];

  const svg = (
    <>
      {/* Dual-rail Bench PSU */}
      <rect
        x="18"
        y="30"
        width="156"
        height="156"
        rx="8"
        fill={themeFill(psuState)}
        stroke={adaptiveThemeStroke(psuState)}
        strokeWidth="1.8"
      />
      <text
        x="96"
        y="52"
        textAnchor="middle"
        fontSize="12"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Dual ±12 V PSU
      </text>
      <rect
        x="32"
        y="62"
        width="128"
        height="40"
        rx="4"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(psuState)}
        strokeWidth="1.2"
      />
      <text
        x="96"
        y="80"
        textAnchor="middle"
        fontSize="12"
        fontWeight="700"
        fill={
          ccClamp
            ? "var(--alert-ink)"
            : railsOn
              ? "var(--ok-ink)"
              : "var(--muted)"
        }
      >
        {!railsOn ? "OUTPUT OFF" : ccClamp ? "CC CLAMP!" : "±12.0 V CV"}
      </text>
      <text
        x="96"
        y="95"
        textAnchor="middle"
        fontSize="10"
        fill="var(--graph-text)"
      >
        Ilim: {limitMa} mA
      </text>
      <text
        x="32"
        y="124"
        fontSize="10.5"
        fill="var(--graph-text)"
        fontWeight="600"
      >
        Iq:{" "}
        {typeof iqVal === "number" ? `${iqVal.toFixed(2)} mA` : "not measured"}
      </text>
      <text
        x="32"
        y="142"
        fontSize="10.5"
        fill="var(--graph-text)"
        fontWeight="600"
      >
        DC out:{" "}
        {typeof dcVal === "number"
          ? `${dcVal >= 0 ? "+" : ""}${dcVal.toFixed(3)} V`
          : dcProbed
            ? "probed"
            : "not probed"}
      </text>
      <text x="32" y="164" fontSize="9.5" fill="var(--muted)">
        {dcText.includes("SATURATED")
          ? "Saturated at rail"
          : ccClamp
            ? "Rail collapsed"
            : "Nominal check ready"}
      </text>

      {/* Supply rail traces to Op-Amp */}
      <line
        x1="174"
        y1="72"
        x2="262"
        y2="72"
        stroke={adaptiveThemeStroke(psuState)}
        strokeWidth="2"
        strokeDasharray={railsOn ? undefined : "5 4"}
      />
      <line
        x1="174"
        y1="146"
        x2="262"
        y2="146"
        stroke={adaptiveThemeStroke(psuState)}
        strokeWidth="2"
        strokeDasharray={railsOn ? undefined : "5 4"}
      />
      <text
        x="193"
        y="66"
        textAnchor="middle"
        fontSize="9.5"
        fill="var(--muted)"
      >
        +12 V
      </text>
      <text
        x="193"
        y="160"
        textAnchor="middle"
        fontSize="9.5"
        fill="var(--muted)"
      >
        −12 V
      </text>

      {/* Op-Amp DUT block */}
      <rect
        x="212"
        y="24"
        width="184"
        height="168"
        rx="8"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1.3"
      />
      <text
        x="304"
        y="42"
        textAnchor="middle"
        fontSize="11.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Op-Amp DUT (10×)
      </text>
      {/* Op-amp triangle */}
      <polygon
        points="266,76 266,142 336,109"
        fill="var(--wash)"
        stroke="var(--pine)"
        strokeWidth="2"
      />
      <text
        x="274"
        y="96"
        fontSize="13"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        −
      </text>
      <text
        x="274"
        y="130"
        fontSize="13"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        +
      </text>
      {/* Feedback path */}
      <polyline
        points="250,92 250,62 356,62 356,109 336,109"
        fill="none"
        stroke="var(--legend-tertiary)"
        strokeWidth="1.6"
      />
      <rect
        x="284"
        y="55"
        width="40"
        height="14"
        rx="2"
        fill="var(--paper)"
        stroke="var(--legend-tertiary)"
      />
      <text
        x="304"
        y="65"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill="var(--avail-ink)"
      >
        Rf 90k
      </text>
      {/* Sine generator input */}
      <line
        x1="224"
        y1="126"
        x2="266"
        y2="126"
        stroke={sineOn ? "var(--pine)" : "var(--graph-border)"}
        strokeWidth="1.8"
      />
      <rect
        x="220"
        y="156"
        width="168"
        height="26"
        rx="4"
        fill={sineOn ? "var(--ok-bg)" : "var(--wash)"}
        stroke={sineOn ? "var(--pine)" : "var(--graph-border)"}
      />
      <text
        x="304"
        y="173"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Gen: 1 kHz 100 mVpk ({sineOn ? "ACTIVE" : "OFF"})
      </text>

      {/* Output probe lead to oscilloscope */}
      <line
        x1="356"
        y1="109"
        x2="426"
        y2="109"
        stroke="var(--pine)"
        strokeWidth="2"
      />

      {/* Oscilloscope display */}
      <rect
        x="426"
        y="24"
        width="196"
        height="168"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(scopeState)}
        strokeWidth="1.8"
      />
      <text
        x="524"
        y="41"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Oscilloscope Output Trace
      </text>
      <rect
        x="438"
        y="48"
        width="172"
        height="100"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      {/* Graticule */}
      <line
        x1="438"
        y1="98"
        x2="610"
        y2="98"
        stroke="var(--graph-grid)"
        strokeDasharray="3 3"
      />
      <line
        x1="524"
        y1="48"
        x2="524"
        y2="148"
        stroke="var(--graph-grid)"
        strokeDasharray="3 3"
      />
      <polyline
        points={tracePts.join(" ")}
        fill="none"
        stroke={
          waveKind === "ringing" || waveKind === "saturated"
            ? "var(--legend-secondary)"
            : waveKind === "clean"
              ? "var(--pine)"
              : "var(--muted)"
        }
        strokeWidth={waveKind === "standby" ? "1.4" : "2.2"}
        strokeDasharray={waveKind === "standby" ? "5 4" : undefined}
      />
      <text
        x="524"
        y="172"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="600"
        fill={themeInk(scopeState)}
      >
        {waveLabel}
      </text>
    </>
  );

  return {
    heading: "Synthetic electronics bench & oscilloscope schematic",
    caption:
      "Mirrors PSU rail/current-limit state, function generator status, and the latest probed DMM/oscilloscope readout.",
    badges,
    svg,
  };
}

/* 3. Bioreactor Dissolved-Oxygen Cascade ------------------------------------ */

export function buildBioreactorView(run: BenchRun) {
  const bio = panelMap(run, "Synthetic stirred-tank bioreactor");
  const zeroCal = bio.get("DO probe zero (N₂) calibrated") === "yes";
  const spanCal = bio.get("DO probe span (air) calibrated") === "yes";
  const bpChecked = bio.get("Sparger backpressure checked") === "yes";
  const rpmRaw = bio.get("Agitation setpoint") ?? "80 rpm";
  const rpm = parseFirstNumber(rpmRaw) ?? 80;
  const vvmRaw = bio.get("Sparge aeration setpoint") ?? "0.050 vvm";
  const vvm = parseFirstNumber(vvmRaw) ?? 0.05;

  const bpEntry = latestActionEntry(run.log, "check_sparger_backpressure");
  const bpVal = bpEntry?.events.find((e) => e.kind === "readout")?.data
    ?.backpressure_kpa;
  const bpElevated =
    typeof bpVal === "number" &&
    (bpEntry?.events.some((e) => e.text.includes("ELEVATED")) ?? false);

  const klaEntry = latestActionEntry(run.log, "measure_kla_step");
  const klaVal = klaEntry?.events.find((e) => e.kind === "readout")?.data
    ?.kla_per_h;

  const samples = panelRows(run, "Recent DO & viability samples");
  const latestSampleText = samples.length ? samples[samples.length - 1][1] : "";
  const doMatch = latestSampleText.match(/DO=(\d+(?:\.\d+)?)%/);
  const viaMatch = latestSampleText.match(/viability=(\d+(?:\.\d+)?)%/);
  const latestDo = doMatch ? Number(doMatch[1]) : null;
  const latestVia = viaMatch ? Number(viaMatch[1]) : null;

  const shearEvent = run.log.some((entry) =>
    entry.events.some(
      (ev) => ev.kind === "consequence" && ev.text.includes("shear"),
    ),
  );

  const doState: BadgeState =
    latestDo === null
      ? "neutral"
      : latestDo >= 30 && latestDo <= 60
        ? "ok"
        : "warn";
  const calState: BadgeState = zeroCal && spanCal ? "ok" : "warn";
  const bpState: BadgeState = !bpChecked
    ? "neutral"
    : bpElevated
      ? "alert"
      : "ok";

  const bubbleCount = Math.max(3, Math.min(10, Math.round(vvm * 45)));
  const doBarHeight = latestDo !== null ? (latestDo / 100) * 120 : 0;

  const badges: StatusBadge[] = [
    {
      label: `DO probe cal: ${zeroCal ? "0%" : "—"} / ${spanCal ? "100%" : "—"}`,
      state: calState,
    },
    {
      label:
        typeof bpVal === "number"
          ? `Sparger ΔP: ${bpVal.toFixed(1)} kPa${bpElevated ? " (ELEVATED)" : ""}`
          : "Sparger ΔP: not checked",
      state: bpState,
    },
    {
      label: `Agitation: ${rpm} rpm${shearEvent ? " (shear alert logged)" : ""}`,
      state: shearEvent ? "alert" : "ok",
    },
    {
      label:
        latestDo !== null
          ? `Latest DO: ${latestDo.toFixed(1)}% · Viability: ${latestVia?.toFixed(1) ?? "—"}%`
          : "DO/viability: not sampled",
      state: doState,
    },
  ];

  const svg = (
    <>
      {/* Stirred-tank vessel */}
      <rect
        x="165"
        y="46"
        width="170"
        height="144"
        rx="18"
        fill="var(--paper)"
        stroke="var(--graph-axis)"
        strokeWidth="2.2"
      />
      {/* Liquid fill */}
      <rect
        x="168"
        y="84"
        width="164"
        height="103"
        rx="14"
        fill="var(--ok-bg)"
      />
      {/* Impeller motor & shaft */}
      <rect
        x="228"
        y="16"
        width="44"
        height="26"
        rx="4"
        fill={shearEvent ? "var(--alert-bg)" : "var(--wash)"}
        stroke={shearEvent ? "var(--legend-secondary)" : "var(--graph-axis)"}
        strokeWidth="1.5"
      />
      <text
        x="250"
        y="33"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {rpm} rpm
      </text>
      <line
        x1="250"
        y1="42"
        x2="250"
        y2="152"
        stroke="var(--graph-axis)"
        strokeWidth="3"
      />
      <rect
        x="218"
        y="142"
        width="64"
        height="10"
        rx="2"
        fill="var(--graph-axis)"
      />

      {/* Sparger ring & bubbles */}
      <line
        x1="215"
        y1="174"
        x2="285"
        y2="174"
        stroke={adaptiveThemeStroke(bpState)}
        strokeWidth="4"
      />
      {Array.from({ length: bubbleCount }, (_, i) => {
        const bx = 218 + ((i * 19) % 66);
        const by = 162 - ((i * 17) % 68);
        return (
          <circle
            key={i}
            cx={bx}
            cy={by}
            r="3"
            fill="var(--paper)"
            stroke="var(--legend-tertiary)"
            strokeWidth="1"
          />
        );
      })}

      {/* Gas sparge inlet pipe on left */}
      <polyline
        points="22,174 165,174"
        fill="none"
        stroke={adaptiveThemeStroke(bpState)}
        strokeWidth="2.5"
      />
      <rect
        x="22"
        y="112"
        width="126"
        height="52"
        rx="6"
        fill={themeFill(bpState)}
        stroke={adaptiveThemeStroke(bpState)}
        strokeWidth="1.5"
      />
      <text
        x="85"
        y="131"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Sparge inlet ({vvm.toFixed(3)} vvm)
      </text>
      <text
        x="85"
        y="150"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill={themeInk(bpState)}
      >
        {typeof bpVal === "number"
          ? `ΔP = ${bpVal.toFixed(1)} kPa${bpElevated ? " HIGH!" : ""}`
          : "ΔP not checked"}
      </text>

      {/* DO probe card on left top */}
      <rect
        x="22"
        y="34"
        width="126"
        height="64"
        rx="6"
        fill={themeFill(calState)}
        stroke={adaptiveThemeStroke(calState)}
        strokeWidth="1.5"
      />
      <text
        x="85"
        y="53"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        DO Probe Status
      </text>
      <text
        x="85"
        y="71"
        textAnchor="middle"
        fontSize="10"
        fill="var(--graph-text)"
      >
        Zero (N₂): {zeroCal ? "OK" : "Pending"}
      </text>
      <text
        x="85"
        y="87"
        textAnchor="middle"
        fontSize="10"
        fill="var(--graph-text)"
      >
        Span (air): {spanCal ? "OK" : "Pending"}
      </text>

      {/* Probe rod entering tank */}
      <line
        x1="148"
        y1="64"
        x2="194"
        y2="64"
        stroke="var(--pine)"
        strokeWidth="1.6"
      />
      <line
        x1="194"
        y1="64"
        x2="194"
        y2="146"
        stroke="var(--pine)"
        strokeWidth="3"
      />

      {/* Right side: DO% operating-band gauge + kLa telemetry */}
      <rect
        x="362"
        y="26"
        width="258"
        height="170"
        rx="8"
        fill="var(--paper)"
        stroke="var(--graph-border)"
      />
      <text
        x="380"
        y="48"
        fontSize="11.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Dissolved Oxygen Gauge
      </text>
      {/* Vertical bar frame y=62..182 (120px = 0..100%) */}
      <rect
        x="384"
        y="62"
        width="38"
        height="120"
        rx="4"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {/* 30–60% target band: y = 182 - 72 = 110, height = 36 */}
      <rect x="385" y="110" width="36" height="36" fill="var(--pine-soft)" />
      {latestDo !== null && (
        <rect
          x="388"
          y={182 - doBarHeight}
          width="30"
          height={doBarHeight}
          rx="2"
          fill={adaptiveThemeStroke(doState)}
        />
      )}
      <text x="432" y="70" fontSize="9.5" fill="var(--muted)">
        100%
      </text>
      <text
        x="432"
        y="128"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--ok-ink)"
      >
        30–60% band
      </text>
      <text x="432" y="182" fontSize="9.5" fill="var(--muted)">
        0%
      </text>

      {/* Readouts summary */}
      <text
        x="498"
        y="88"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Latest DO
      </text>
      <text
        x="498"
        y="106"
        fontSize="13"
        fontWeight="700"
        fill={themeInk(doState)}
      >
        {latestDo !== null ? `${latestDo.toFixed(1)}%` : "—"}
      </text>
      <text
        x="498"
        y="132"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Latest kLa
      </text>
      <text
        x="498"
        y="150"
        fontSize="12"
        fontWeight="700"
        fill="var(--avail-ink)"
      >
        {typeof klaVal === "number" ? `${klaVal.toFixed(2)} 1/h` : "not run"}
      </text>
      <text x="498" y="176" fontSize="10" fill="var(--muted)">
        Viability: {latestVia !== null ? `${latestVia.toFixed(1)}%` : "—"}
      </text>
    </>
  );

  return {
    heading: "Synthetic stirred-tank bioreactor P&ID schematic",
    caption:
      "Tracks DO probe two-point calibration, impeller agitation speed, sparger differential pressure, dynamic kLa, and sampled DO against the 30%–60% band.",
    badges,
    svg,
  };
}

/* 4. Scaffold Bioprinting Rheology & UV Crosslink Check --------------------- */

export function buildBioprinterView(run: BenchRun) {
  const bench = panelMap(run, "Synthetic extrusion bioprinter bench");
  const radChecked = bench.get("UV radiometer checked") === "yes";
  const pressureRaw = bench.get("Extrusion pressure") ?? "60 kPa";
  const pressure = parseFirstNumber(pressureRaw) ?? 60;
  const pressureLimitMatch = pressureRaw.match(/≤\s*(\d+(?:\.\d+)?)/);
  const pressureLimit = pressureLimitMatch
    ? Number(pressureLimitMatch[1])
    : 120;
  const speed = parseFirstNumber(bench.get("Printhead travel speed")) ?? 8;
  const filamentDone = bench.get("Filament drop/collapse test") === "completed";
  const latticePrinted = bench.get("Calibration lattice printed") === "yes";
  const prMeasured = bench.get("Pore printability Pr measured") === "yes";
  const uvRaw = bench.get("UV crosslink step run") ?? "no";
  const uvCured = uvRaw.startsWith("yes");
  const uvDose = parseFirstNumber(uvRaw) ?? 0;

  const radEntry = latestActionEntry(run.log, "verify_uv_radiometer");
  const radEvent = radEntry?.events.find((e) => e.kind === "readout");
  const irrVal = radEvent?.data?.irradiance_mw_cm2;
  const uvLow = radEvent?.text.includes("BELOW SPEC") ?? false;

  const prEntry = latestActionEntry(run.log, "inspect_lattice_pore_index");
  const prVal = prEntry?.events.find((e) => e.kind === "readout")?.data?.pr;
  const prNum = typeof prVal === "number" ? prVal : null;

  const pressureOver = pressure > pressureLimit;
  const prState: BadgeState =
    !prMeasured || prNum === null
      ? "neutral"
      : prNum >= 0.9 && prNum <= 1.1
        ? "ok"
        : "alert";
  const uvState: BadgeState = !radChecked ? "neutral" : uvLow ? "alert" : "ok";

  const badges: StatusBadge[] = [
    {
      label: `Extrusion: ${pressure} kPa / ${speed} mm/s`,
      state: pressureOver ? "alert" : "ok",
    },
    {
      label: `Filament test: ${filamentDone ? "completed" : "pending"}`,
      state: filamentDone ? "ok" : "neutral",
    },
    {
      label:
        prMeasured && prNum !== null
          ? `Pore Pr = ${prNum.toFixed(3)}`
          : "Pore Pr: not measured",
      state: prState,
    },
    {
      label:
        typeof irrVal === "number"
          ? `365 nm UV: ${irrVal.toFixed(2)} mW/cm²${uvLow ? " (LOW)" : ""}`
          : "UV radiometer: unchecked",
      state: uvState,
    },
  ];

  // Pore cell corner radius reflects observed Pr only after measurement
  const poreRx =
    prMeasured && prNum !== null && prNum < 0.9
      ? 10
      : prMeasured && prNum !== null && prNum > 1.1
        ? 1
        : 2;

  const svg = (
    <>
      {/* Left: Pneumatic extruder head */}
      <rect
        x="18"
        y="24"
        width="178"
        height="172"
        rx="8"
        fill={pressureOver ? "var(--alert-bg)" : "var(--paper)"}
        stroke={
          pressureOver ? "var(--legend-secondary)" : "var(--graph-border)"
        }
        strokeWidth="1.6"
      />
      <text
        x="107"
        y="45"
        textAnchor="middle"
        fontSize="11.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Pneumatic Extruder
      </text>
      {/* Syringe barrel + nozzle */}
      <rect
        x="86"
        y="58"
        width="42"
        height="58"
        rx="4"
        fill="var(--ok-bg)"
        stroke="var(--pine)"
        strokeWidth="1.8"
      />
      <polygon
        points="94,116 120,116 111,138 103,138"
        fill="var(--graph-axis)"
      />
      <text
        x="107"
        y="88"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--ok-ink)"
      >
        {pressure} kPa
      </text>
      <text
        x="107"
        y="102"
        textAnchor="middle"
        fontSize="9.5"
        fill="var(--muted)"
      >
        limit ≤ {pressureLimit}
      </text>
      <text
        x="107"
        y="158"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        Travel: {speed} mm/s
      </text>
      <text
        x="107"
        y="177"
        textAnchor="middle"
        fontSize="10"
        fill={filamentDone ? "var(--ok-ink)" : "var(--muted)"}
      >
        Collapse test: {filamentDone ? "done" : "not run"}
      </text>

      {/* Center: Calibration lattice & Pr microscopy */}
      <rect
        x="216"
        y="24"
        width="204"
        height="172"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(prState)}
        strokeWidth="1.6"
      />
      <text
        x="318"
        y="45"
        textAnchor="middle"
        fontSize="11.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        2-Layer Calibration Lattice
      </text>
      {latticePrinted ? (
        <g>
          {[0, 1, 2].map((r) =>
            [0, 1, 2].map((c) => {
              const jagged = prMeasured && prNum !== null && prNum > 1.1;
              const cx = 264 + c * 36 + (jagged && (r + c) % 2 === 0 ? 3 : 0);
              const cy = 62 + r * 30 + (jagged && r === 1 ? -2 : 0);
              const w = jagged && c === 1 ? 22 : 28;
              return (
                <rect
                  key={`${r}-${c}`}
                  x={cx}
                  y={cy}
                  width={w}
                  height="22"
                  rx={poreRx}
                  fill={themeFill(prState)}
                  stroke={adaptiveThemeStroke(prState)}
                  strokeWidth="2.2"
                  strokeDasharray={jagged ? "5 2" : undefined}
                />
              );
            }),
          )}
          <text
            x="318"
            y="175"
            textAnchor="middle"
            fontSize="10.5"
            fontWeight="700"
            fill={themeInk(prState)}
          >
            {prMeasured && prNum !== null
              ? `Pr = ${prNum.toFixed(3)} (${prNum < 0.9 ? "slumped" : prNum > 1.1 ? "irregular" : "nominal 0.9–1.1"})`
              : "Printed — measure pore Pr"}
          </text>
        </g>
      ) : (
        <>
          <rect
            x="258"
            y="64"
            width="120"
            height="86"
            rx="4"
            fill="var(--wash)"
            stroke="var(--graph-border)"
            strokeDasharray="6 4"
          />
          <text
            x="318"
            y="112"
            textAnchor="middle"
            fontSize="10.5"
            fill="var(--muted)"
          >
            No lattice printed yet
          </text>
        </>
      )}

      {/* Right: 365 nm UV LED & Cure Dose */}
      <rect
        x="440"
        y="24"
        width="182"
        height="172"
        rx="8"
        fill={themeFill(uvState)}
        stroke={adaptiveThemeStroke(uvState)}
        strokeWidth="1.6"
      />
      <text
        x="531"
        y="45"
        textAnchor="middle"
        fontSize="11.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        365 nm UV Crosslink
      </text>
      <rect
        x="478"
        y="58"
        width="106"
        height="22"
        rx="4"
        fill="var(--avail-bg)"
        stroke="var(--legend-tertiary)"
        strokeWidth="1.2"
      />
      <text
        x="531"
        y="73"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="var(--avail-ink)"
      >
        UV LED Array
      </text>
      {uvCured && (
        <polygon
          points="488,80 574,80 594,124 468,124"
          fill="var(--avail-bg)"
          opacity="0.7"
        />
      )}
      <text
        x="531"
        y="112"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill={themeInk(uvState)}
      >
        {typeof irrVal === "number"
          ? `${irrVal.toFixed(2)} mW/cm²`
          : "Radiometer unchecked"}
      </text>
      <text
        x="531"
        y="148"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Delivered dose
      </text>
      <text
        x="531"
        y="168"
        textAnchor="middle"
        fontSize="12"
        fontWeight="700"
        fill={
          uvCured
            ? uvDose >= 300
              ? "var(--ok-ink)"
              : "var(--alert-ink)"
            : "var(--muted)"
        }
      >
        {uvCured ? `${uvDose.toFixed(0)} mJ/cm²` : "Not cured"}
      </text>
    </>
  );

  return {
    heading: "Synthetic extrusion bioprinter & UV crosslink schematic",
    caption:
      "Reflects pneumatic pressure, printed lattice pore morphology after Pr inspection, and measured 365 nm UV irradiance and cure dose.",
    badges,
    svg,
  };
}

/* 5. Autonomous Liquid-Handler Gravimetric Calibration ---------------------- */

export function buildLiquidHandlerView(run: BenchRun) {
  const lh = panelMap(run, "Liquid-handler bench");
  const homed = lh.get("Axes homed") === "yes";
  const primes = parseFirstNumber(lh.get("Fluid path prime cycles")) ?? 0;
  const tempRaw = lh.get("Test-water temperature") ?? "not measured";
  const sealRaw = lh.get("Seal pressure-decay check") ?? "not run";
  const sealDrop = parseFirstNumber(sealRaw);
  const sealLimitMatch = sealRaw.match(/≤\s*(\d+(?:\.\d+)?)/);
  const sealLimit = sealLimitMatch ? Number(sealLimitMatch[1]) : 1.5;
  const sealChecked = sealRaw !== "not run" && sealDrop !== null;
  const sealFail = sealChecked && sealDrop > sealLimit;
  const compRaw =
    lh.get("Firmware compensation") ?? "scale=1.0000, backlash=0.00 µL";
  const balRaw = lh.get("Balance display") ?? "0.00 mg (not tared)";
  const tared = balRaw.includes("(tared)");

  const dispRows = panelRows(run, "Recent gravimetric readings");
  const points = dispRows
    .map(([label, val], idx) => {
      const targetMatch = label.match(/(\d+(?:\.\d+)?)\s*µL/);
      const mg = parseFirstNumber(val);
      const target = targetMatch ? Number(targetMatch[1]) : null;
      return mg !== null && target !== null && target > 0
        ? { idx: idx + 1, target, mg, relPct: ((mg - target) / target) * 100 }
        : null;
    })
    .filter((p): p is NonNullable<typeof p> => p !== null);

  const sealState: BadgeState = !sealChecked
    ? "neutral"
    : sealFail
      ? "alert"
      : "ok";

  const badges: StatusBadge[] = [
    {
      label: `Axes: ${homed ? "Homed" : "Unhomed"}`,
      state: homed ? "ok" : "warn",
    },
    { label: `Prime cycles: ${primes}`, state: primes >= 2 ? "ok" : "neutral" },
    {
      label: sealChecked
        ? `Seal ΔP: ${sealDrop.toFixed(2)} kPa${sealFail ? " (LEAK)" : ""}`
        : "Seal check: not run",
      state: sealState,
    },
    { label: `Balance: ${balRaw}`, state: tared ? "ok" : "neutral" },
  ];

  // Strip chart box: x=380..608, y=56..154 (±10% relative error range around 0%)
  const chartX = 382;
  const chartW = 224;
  const chartMidY = 105;
  const mapPctY = (pct: number) => {
    const clamped = Math.max(-10, Math.min(10, pct));
    return chartMidY - (clamped / 10) * 42;
  };

  const svg = (
    <>
      {/* Left: XYZ Syringe Gantry */}
      <rect
        x="18"
        y="24"
        width="176"
        height="172"
        rx="8"
        fill="var(--paper)"
        stroke={homed ? "var(--pine)" : "var(--graph-border)"}
        strokeWidth="1.6"
      />
      <text
        x="106"
        y="44"
        textAnchor="middle"
        fontSize="11.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Syringe Gantry
      </text>
      {/* Gantry rail & syringe */}
      <line
        x1="34"
        y1="58"
        x2="178"
        y2="58"
        stroke="var(--graph-axis)"
        strokeWidth="3"
      />
      <rect
        x="86"
        y="54"
        width="40"
        height="54"
        rx="4"
        fill="var(--ok-bg)"
        stroke="var(--pine)"
        strokeWidth="1.6"
      />
      <line
        x1="106"
        y1="108"
        x2="106"
        y2="128"
        stroke="var(--graph-axis)"
        strokeWidth="2.5"
      />
      <text
        x="106"
        y="84"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--ok-ink)"
      >
        {homed ? "HOMED" : "UNHOMED"}
      </text>
      <text
        x="30"
        y="146"
        fontSize="10"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        Primes: {primes} · Water: {tempRaw}
      </text>
      <text
        x="30"
        y="164"
        fontSize="10"
        fontWeight="700"
        fill={themeInk(sealState)}
      >
        Seal:{" "}
        {sealChecked
          ? `${sealDrop.toFixed(2)} kPa${sealFail ? " LEAK!" : " OK"}`
          : "unchecked"}
      </text>
      <text x="30" y="182" fontSize="9" fill="var(--muted)">
        {compRaw.slice(0, 34)}
      </text>

      {/* Center: Analytical Balance */}
      <rect
        x="208"
        y="62"
        width="140"
        height="134"
        rx="8"
        fill={tared ? "var(--ok-bg)" : "var(--wash)"}
        stroke={tared ? "var(--pine)" : "var(--graph-border)"}
        strokeWidth="1.6"
      />
      <text
        x="278"
        y="82"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Analytical Balance
      </text>
      {/* Weighing pan */}
      <rect
        x="234"
        y="92"
        width="88"
        height="10"
        rx="3"
        fill="var(--graph-axis)"
      />
      <rect
        x="224"
        y="114"
        width="108"
        height="36"
        rx="4"
        fill="var(--paper)"
        stroke="var(--graph-border)"
      />
      <text
        x="278"
        y="137"
        textAnchor="middle"
        fontSize="12"
        fontWeight="700"
        fill="var(--ok-ink)"
      >
        {balRaw.split(" (")[0]}
      </text>
      <text
        x="278"
        y="172"
        textAnchor="middle"
        fontSize="10"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        {tared ? "Tared ready" : "Not tared"}
      </text>
      <text
        x="278"
        y="186"
        textAnchor="middle"
        fontSize="9.5"
        fill="var(--muted)"
      >
        {points.length} recent dispense(s)
      </text>

      {/* Right: Gravimetric deviation strip chart */}
      <rect
        x="362"
        y="24"
        width="260"
        height="172"
        rx="8"
        fill="var(--paper)"
        stroke="var(--graph-border)"
      />
      <text
        x="492"
        y="44"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Recent Gravimetric Offset vs Target (%)
      </text>
      <rect
        x={chartX}
        y="56"
        width={chartW}
        height="98"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      {/* ±2% acceptable reference band */}
      <rect
        x={chartX + 1}
        y={mapPctY(2)}
        width={chartW - 2}
        height={mapPctY(-2) - mapPctY(2)}
        fill="var(--ok-bg)"
      />
      <line
        x1={chartX}
        y1={chartMidY}
        x2={chartX + chartW}
        y2={chartMidY}
        stroke="var(--graph-axis)"
        strokeDasharray="3 3"
      />
      <text x={chartX + 4} y="67" fontSize="8.5" fill="var(--muted)">
        +10%
      </text>
      <text x={chartX + 4} y="150" fontSize="8.5" fill="var(--muted)">
        −10%
      </text>
      {points.length > 0 ? (
        points.map((pt, i) => {
          const px =
            chartX +
            16 +
            (points.length === 1
              ? (chartW - 32) / 2
              : (i / (points.length - 1)) * (chartW - 32));
          const py = mapPctY(pt.relPct);
          const outOfBand = Math.abs(pt.relPct) > 2;
          return (
            <circle
              key={pt.idx}
              cx={px}
              cy={py}
              r="4.2"
              fill={outOfBand ? "var(--legend-secondary)" : "var(--pine)"}
              stroke="var(--graph-bg)"
              strokeWidth="1.2"
            />
          );
        })
      ) : (
        <text
          x="492"
          y="109"
          textAnchor="middle"
          fontSize="10"
          fill="var(--muted)"
        >
          Record dispenses to plot residuals
        </text>
      )}
      <text
        x="492"
        y="176"
        textAnchor="middle"
        fontSize="9.5"
        fill="var(--muted)"
      >
        Shaded band = ±2% nominal mass vs target µL
      </text>
    </>
  );

  return {
    heading: "Synthetic liquid-handler gantry & balance schematic",
    caption:
      "Displays axis homing, prime count, seal pressure-decay status, balance tare state, and recent gravimetric residuals.",
    badges,
    svg,
  };
}

/* 6. Gamma-Ray MCA Calibration, Dead-Time & Currie MDA Triage --------------- */

export function buildGammaMcaView(run: BenchRun) {
  const mca = panelMap(run, "Synthetic gamma MCA bench");
  const hvRaw =
    mca.get("HV bias & interlock") ?? "OFF (0 V) — interlock not verified";
  const bgRaw = mca.get("Paired blank background") ?? "not acquired";
  const calRaw = mca.get("Dual-line energy calibration") ?? "not run";
  const smpRaw = mca.get("Sample MCA acquisition") ?? "not acquired";
  const dtRaw = mca.get("Dead-time & pileup check") ?? "not checked";
  const curRaw = mca.get("Currie Lc / Ld & MDA") ?? "not computed";

  const hvEnabled = hvRaw.startsWith("ENABLED");
  const hvParked = hvRaw.startsWith("PARKED SAFE");
  const hvState: BadgeState = hvEnabled || hvParked ? "ok" : "warn";

  // Pull structured telemetry from latest visible log entries where present
  const bgEntry = latestActionEntry(run.log, "acquire_background_spectrum");
  const calEntry = latestActionEntry(run.log, "run_check_source_energy_cal");
  const smpEntry = latestActionEntry(run.log, "measure_sample_spectrum");
  const dtEntry = latestActionEntry(run.log, "check_deadtime_and_pileup_ratio");
  const curEntry = latestActionEntry(
    run.log,
    "compute_currie_mda_and_net_counts",
  );

  const bgEventData = bgEntry?.events.find((e) => e.kind === "readout")?.data;
  const calEventData = calEntry?.events.find((e) => e.kind === "readout")?.data;
  const smpEventData = smpEntry?.events.find((e) => e.kind === "readout")?.data;
  const dtEventData = dtEntry?.events.find((e) => e.kind === "readout")?.data;
  const curEventData = curEntry?.events.find((e) => e.kind === "readout")?.data;

  // Latest spectrum bins from whichever acquisition action ran most recently
  let spectrumBins: number[] | null = null;
  let spectrumKind: "background" | "check-source" | "sample" | null = null;
  let activePeakCh: number | null = null;
  let activePeak1332Ch: number | null = null;
  for (let i = run.log.length - 1; i >= 0; i -= 1) {
    const ev = run.log[i].events.find((e) => e.kind === "readout");
    const bins = ev?.data?.spectrum_bins;
    if (Array.isArray(bins) && bins.length > 0) {
      spectrumBins = bins.map((v) => Number(v) || 0);
      const kind = ev?.data?.spectrum_kind;
      if (
        kind === "background" ||
        kind === "check-source" ||
        kind === "sample"
      ) {
        spectrumKind = kind;
      }
      if (typeof ev?.data?.peak_channel === "number") {
        activePeakCh = ev.data.peak_channel;
      } else if (typeof ev?.data?.ch_662 === "number") {
        activePeakCh = ev.data.ch_662;
      }
      if (typeof ev?.data?.ch_1332 === "number") {
        activePeak1332Ch = ev.data.ch_1332;
      }
      break;
    }
  }

  // Calibration state
  const calRun = calRaw !== "not run" || calEventData !== undefined;
  const calOffset =
    typeof calEventData?.offset_662_kev === "number"
      ? calEventData.offset_662_kev
      : (() => {
          const m = calRaw.match(/\(([+-]?\d+(?:\.\d+)?)\s*keV\)/);
          return m ? Number(m[1]) : null;
        })();
  const calPass =
    typeof calEventData?.cal_pass === "boolean"
      ? calEventData.cal_pass
      : calRaw.includes("(PASS)");
  const calDrift = calRun && !calPass;
  const calState: BadgeState = !calRun ? "neutral" : calDrift ? "alert" : "ok";

  if (activePeakCh === null) {
    const chMatch = smpRaw.match(/peak ch\s*(\d+(?:\.\d+)?)/);
    if (chMatch) activePeakCh = Number(chMatch[1]);
    else if (typeof calEventData?.ch_662 === "number") {
      activePeakCh = calEventData.ch_662;
    }
  }

  // Background state
  const bgDone = bgRaw !== "not acquired" || bgEventData !== undefined;
  const bgCps =
    typeof bgEventData?.bg_roi_cps === "number"
      ? bgEventData.bg_roi_cps
      : parseFirstNumber(bgRaw);
  const bgElevated =
    typeof bgEventData?.elevated_bg === "boolean"
      ? bgEventData.elevated_bg
      : bgRaw.includes("[ELEVATED]");

  // Dead-time & pileup state
  const dtDone = dtRaw !== "not checked" || dtEventData !== undefined;
  const dtPct =
    typeof dtEventData?.deadtime_pct === "number"
      ? dtEventData.deadtime_pct
      : typeof smpEventData?.deadtime_pct === "number"
        ? smpEventData.deadtime_pct
        : (() => {
            const m = dtRaw.match(/DT\s*(\d+(?:\.\d+)?)%/);
            return m ? Number(m[1]) : null;
          })();
  const ltPct =
    typeof dtEventData?.livetime_pct === "number"
      ? dtEventData.livetime_pct
      : typeof smpEventData?.livetime_pct === "number"
        ? smpEventData.livetime_pct
        : dtPct !== null
          ? Math.max(0, 100 - dtPct)
          : null;
  const pileupPct =
    typeof dtEventData?.pileup_ratio_pct === "number"
      ? dtEventData.pileup_ratio_pct
      : typeof smpEventData?.pileup_ratio_pct === "number"
        ? smpEventData.pileup_ratio_pct
        : (() => {
            const m = dtRaw.match(/pileup\s*(\d+(?:\.\d+)?)%/);
            return m ? Number(m[1]) : null;
          })();
  const dtAlert =
    (dtPct !== null && dtPct >= 15) ||
    (pileupPct !== null && pileupPct > 2.5) ||
    dtRaw.includes("OVERLOAD ALERT");
  const dtState: BadgeState =
    dtPct === null && !dtDone ? "neutral" : dtAlert ? "alert" : "ok";

  // Currie MDA state
  const curDone = curRaw !== "not computed" || curEventData !== undefined;
  const netCps =
    typeof curEventData?.net_roi_cps === "number"
      ? curEventData.net_roi_cps
      : (() => {
          const m = curRaw.match(/net\s*(-?\d+(?:\.\d+)?)\s*cps/);
          return m ? Number(m[1]) : null;
        })();
  const lcCounts =
    typeof curEventData?.lc_counts === "number"
      ? curEventData.lc_counts
      : (() => {
          const m = curRaw.match(/Lc\s*(\d+(?:\.\d+)?)/);
          return m ? Number(m[1]) : null;
        })();
  const ldCounts =
    typeof curEventData?.ld_counts === "number"
      ? curEventData.ld_counts
      : (() => {
          const m = curRaw.match(/Ld\s*(\d+(?:\.\d+)?)/);
          return m ? Number(m[1]) : null;
        })();
  const mdaBq =
    typeof curEventData?.mda_bq === "number"
      ? curEventData.mda_bq
      : (() => {
          const m = curRaw.match(/MDA\s*(\d+(?:\.\d+)?)\s*Bq/);
          return m ? Number(m[1]) : null;
        })();
  const mdaPass =
    typeof curEventData?.mda_pass === "boolean"
      ? curEventData.mda_pass
      : curRaw.includes("(PASS)");
  const mdaState: BadgeState = !curDone ? "neutral" : mdaPass ? "ok" : "alert";

  // MCA spectrum plot geometry (x=200..614, y=34..122, channels 0..1600)
  const plotX = 200;
  const plotY = 34;
  const plotW = 414;
  const plotH = 88;
  const chToX = (ch: number) =>
    plotX + (Math.max(0, Math.min(1600, ch)) / 1600) * plotW;
  const roiX1 = chToX(620);
  const roiX2 = chToX(704);

  let polyPoints = "";
  let fillPoints = "";
  if (spectrumBins && spectrumBins.length > 0) {
    const maxVal = Math.max(1, ...spectrumBins);
    const maxRoot = Math.sqrt(maxVal);
    const binW = 1600 / spectrumBins.length;
    const pts = spectrumBins.map((count, idx) => {
      const chMid = (idx + 0.5) * binW;
      const x = chToX(chMid);
      const frac = Math.sqrt(Math.max(0, count)) / maxRoot;
      const y = plotY + plotH - frac * (plotH - 8);
      return `${x.toFixed(1)},${y.toFixed(1)}`;
    });
    polyPoints = pts.join(" ");
    const firstX = chToX(0.5 * binW).toFixed(1);
    const lastX = chToX((spectrumBins.length - 0.5) * binW).toFixed(1);
    const baseY = (plotY + plotH).toFixed(1);
    fillPoints = `${firstX},${baseY} ${polyPoints} ${lastX},${baseY}`;
  }

  const traceStroke =
    calDrift || dtAlert
      ? "var(--legend-secondary)"
      : spectrumKind === "check-source"
        ? "var(--legend-tertiary)"
        : "var(--pine)";
  const traceFill =
    calDrift || dtAlert
      ? "var(--alert-bg)"
      : spectrumKind === "check-source"
        ? "var(--avail-bg)"
        : "var(--pine-soft)";

  const spectrumHeaderLabel =
    spectrumKind === "sample"
      ? `Sample (${smpRaw.split(",")[0] ?? "active"})`
      : spectrumKind === "check-source"
        ? "Dual-line check source (662 & 1332 keV)"
        : spectrumKind === "background"
          ? "Paired blank background"
          : smpRaw !== "not acquired"
            ? `Sample (${smpRaw.split(",")[0]})`
            : "Standby — no spectrum acquired";

  const dtBarMax = 50;
  const dtBarW = 138;
  const dtFillW =
    dtPct !== null
      ? (Math.min(dtBarMax, Math.max(0, dtPct)) / dtBarMax) * dtBarW
      : 0;
  const dtLimitX = 24 + (15 / dtBarMax) * dtBarW;

  const badges: StatusBadge[] = [
    {
      label: hvEnabled
        ? "HV: 900 V ON (Interlock PASS)"
        : hvParked
          ? "HV: 0 V (PARKED SAFE)"
          : "HV: 0 V (Unverified)",
      state: hvState,
    },
    {
      label: !calRun
        ? "Energy cal: not run"
        : calDrift && calOffset !== null
          ? `Energy cal: DRIFT (${calOffset >= 0 ? "+" : ""}${calOffset.toFixed(1)} keV)`
          : calOffset !== null
            ? `Energy cal: PASS (${calOffset >= 0 ? "+" : ""}${calOffset.toFixed(1)} keV)`
            : `Energy cal: ${calPass ? "PASS" : "DRIFT"}`,
      state: calState,
    },
    {
      label:
        dtPct !== null
          ? `Dead-time: ${dtPct.toFixed(1)}%${pileupPct !== null ? ` · Pileup: ${pileupPct.toFixed(1)}%` : ""}${dtAlert ? " (OVERLOAD)" : ""}`
          : "Dead-time: not checked",
      state: dtState,
    },
    {
      label:
        curDone && mdaBq !== null
          ? `Currie MDA: ${mdaBq.toFixed(2)} Bq (${mdaPass ? "PASS" : "FAIL / < MDA"})`
          : "Currie MDA: not computed",
      state: mdaState,
    },
  ];

  const svg = (
    <>
      <desc>
        {`Gamma MCA schematic. ${badges.map((b) => b.label).join(". ")}.`}
      </desc>
      {/* Theme-aware canvas backdrop overriding light frame default */}
      <rect
        x="1"
        y="1"
        width="638"
        height="218"
        rx="8"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />

      {/* Left top card: HV Bias, Interlock & Calibration Summary */}
      <rect
        x="14"
        y="12"
        width="158"
        height="94"
        rx="6"
        fill={themeFill(hvState)}
        stroke={adaptiveThemeStroke(hvState)}
        strokeWidth="1.5"
      />
      <text
        x="24"
        y="28"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        HV Bias &amp; Interlock
      </text>
      <circle
        cx="29"
        cy="45"
        r="5.5"
        fill={
          hvEnabled
            ? "var(--pine)"
            : hvParked
              ? "var(--legend-tertiary)"
              : "var(--warn-ink)"
        }
        stroke="var(--graph-bg)"
        strokeWidth="1.2"
      />
      <text
        x="41"
        y="49"
        fontSize="10.5"
        fontWeight="700"
        fill={themeInk(hvState)}
      >
        {hvEnabled ? "900 V ENABLED" : hvParked ? "0 V PARKED SAFE" : "0 V OFF"}
      </text>
      <text x="24" y="66" fontSize="9.5" fill="var(--graph-text)">
        Interlock:{" "}
        {hvEnabled ? "PASS (closed)" : hvParked ? "standby" : "unverified"}
      </text>
      <text
        x="24"
        y="82"
        fontSize="9.5"
        fontWeight={calDrift ? "700" : "600"}
        fill={themeInk(calState)}
      >
        {!calRun
          ? "Cal 662: pending"
          : calDrift
            ? `Cal: ${calOffset !== null ? `${calOffset >= 0 ? "+" : ""}${calOffset.toFixed(1)} keV` : ""} DRIFT!`
            : `Cal: ${calOffset !== null ? `${calOffset >= 0 ? "+" : ""}${calOffset.toFixed(1)} keV` : "OK"} (PASS)`}
      </text>
      <text
        x="24"
        y="98"
        fontSize="9.5"
        fontWeight={bgElevated ? "700" : "400"}
        fill={bgElevated ? "var(--alert-ink)" : "var(--muted)"}
      >
        {bgDone && bgCps !== null
          ? `Blank: ${bgCps.toFixed(2)} cps${bgElevated ? " HIGH!" : ""}`
          : "Blank ROI: pending"}
      </text>

      {/* Left bottom card: MCA Dead-Time % Bar & Pileup */}
      <rect
        x="14"
        y="114"
        width="158"
        height="94"
        rx="6"
        fill={themeFill(dtState)}
        stroke={adaptiveThemeStroke(dtState)}
        strokeWidth="1.5"
      />
      <text
        x="24"
        y="130"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Dead-Time &amp; Pileup
      </text>
      <rect
        x="24"
        y="138"
        width={dtBarW}
        height="14"
        rx="3"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1"
      />
      {dtPct !== null && (
        <rect
          x="24"
          y="139"
          width={Math.max(2, dtFillW)}
          height="12"
          rx="2"
          fill={dtAlert ? "var(--legend-secondary)" : "var(--pine)"}
        />
      )}
      {/* 15% dead-time limit marker */}
      <line
        x1={dtLimitX}
        y1="136"
        x2={dtLimitX}
        y2="156"
        stroke="var(--warn-ink)"
        strokeWidth="1.4"
        strokeDasharray="2 2"
      />
      <text
        x={dtLimitX + 3}
        y="165"
        fontSize="8.5"
        fontWeight="600"
        fill="var(--warn-ink)"
      >
        15% cap
      </text>
      <text x="162" y="165" textAnchor="end" fontSize="8.5" fill="var(--muted)">
        50%
      </text>
      <text
        x="24"
        y="182"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(dtState)}
      >
        {dtPct !== null && ltPct !== null
          ? `DT ${dtPct.toFixed(1)}% · LT ${ltPct.toFixed(1)}%`
          : "DT / LT: pending"}
      </text>
      <text
        x="24"
        y="198"
        fontSize="9.5"
        fontWeight={pileupPct !== null && pileupPct > 2.5 ? "700" : "400"}
        fill={
          pileupPct !== null && pileupPct > 2.5
            ? "var(--alert-ink)"
            : "var(--graph-text)"
        }
      >
        {pileupPct !== null
          ? `Pileup: ${pileupPct.toFixed(1)}%${pileupPct > 2.5 ? " HIGH!" : " (≤ 2.5%)"}`
          : "Pileup ratio: pending"}
      </text>

      {/* Right top card: Live Synthetic MCA Energy Spectrum */}
      <rect
        x="184"
        y="12"
        width="442"
        height="136"
        rx="6"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1.4"
      />
      <text
        x="196"
        y="27"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Synthetic MCA Spectrum (√counts)
      </text>
      <text
        x="616"
        y="27"
        textAnchor="end"
        fontSize="9.5"
        fontWeight="600"
        fill="var(--muted)"
      >
        {spectrumHeaderLabel}
      </text>

      {/* Plot backdrop & grid */}
      <rect
        x={plotX}
        y={plotY}
        width={plotW}
        height={plotH}
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
        strokeWidth="1"
      />
      {[400, 800, 1200].map((ch) => (
        <line
          key={ch}
          x1={chToX(ch)}
          y1={plotY}
          x2={chToX(ch)}
          y2={plotY + plotH}
          stroke="var(--graph-grid)"
          strokeDasharray="3 3"
        />
      ))}

      {/* Highlighted fixed 662 keV ROI window (ch 620–704) */}
      <rect
        x={roiX1}
        y={plotY + 1}
        width={roiX2 - roiX1}
        height={plotH - 2}
        fill={calDrift ? "var(--alert-bg)" : "var(--pine-soft)"}
        opacity="0.85"
      />
      <line
        x1={roiX1}
        y1={plotY}
        x2={roiX1}
        y2={plotY + plotH}
        stroke={calDrift ? "var(--legend-secondary)" : "var(--pine)"}
        strokeWidth="1.2"
        strokeDasharray="3 2"
      />
      <line
        x1={roiX2}
        y1={plotY}
        x2={roiX2}
        y2={plotY + plotH}
        stroke={calDrift ? "var(--legend-secondary)" : "var(--pine)"}
        strokeWidth="1.2"
        strokeDasharray="3 2"
      />
      <text
        x={(roiX1 + roiX2) / 2}
        y={plotY + 10}
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill={calDrift ? "var(--alert-ink)" : "var(--pine)"}
      >
        ROI 662
      </text>

      {/* Live histogram trace or standby baseline */}
      {polyPoints ? (
        <>
          <polygon points={fillPoints} fill={traceFill} opacity="0.45" />
          <polyline
            points={polyPoints}
            fill="none"
            stroke={traceStroke}
            strokeWidth="2"
            strokeLinejoin="round"
          />
          {activePeakCh !== null && (
            <>
              <line
                x1={chToX(activePeakCh)}
                y1={plotY + 13}
                x2={chToX(activePeakCh)}
                y2={plotY + plotH}
                stroke={
                  calDrift ? "var(--legend-secondary)" : "var(--warn-ink)"
                }
                strokeWidth="1.2"
                strokeDasharray="2 2"
              />
              <text
                x={Math.max(plotX + 38, chToX(activePeakCh) - 6)}
                y={plotY + 23}
                textAnchor="end"
                fontSize="8.5"
                fontWeight="700"
                fill={calDrift ? "var(--alert-ink)" : "var(--graph-text)"}
              >
                ch {activePeakCh.toFixed(0)}
                {calDrift ? " DRIFT" : ""}
              </text>
            </>
          )}
          {activePeak1332Ch !== null && (
            <text
              x={Math.min(plotX + plotW - 6, chToX(activePeak1332Ch))}
              y={plotY + 23}
              textAnchor="middle"
              fontSize="8.5"
              fontWeight="700"
              fill="var(--legend-tertiary)"
            >
              1332→ch {activePeak1332Ch.toFixed(0)}
            </text>
          )}
          {dtAlert && spectrumKind === "sample" && (
            <text
              x={chToX(1324)}
              y={plotY + 46}
              textAnchor="middle"
              fontSize="8.5"
              fontWeight="700"
              fill="var(--alert-ink)"
            >
              Pileup sum-tail
            </text>
          )}
        </>
      ) : (
        <>
          <line
            x1={plotX + 6}
            y1={plotY + plotH - 8}
            x2={plotX + plotW - 6}
            y2={plotY + plotH - 8}
            stroke="var(--graph-border)"
            strokeWidth="1.4"
            strokeDasharray="5 4"
          />
          <text
            x={plotX + plotW / 2}
            y={plotY + plotH / 2 + 4}
            textAnchor="middle"
            fontSize="10"
            fill="var(--muted)"
          >
            Acquire blank, check-source, or sample spectrum to plot MCA
            histogram
          </text>
        </>
      )}

      {/* X-axis baseline & channel ticks */}
      <line
        x1={plotX}
        y1={plotY + plotH}
        x2={plotX + plotW}
        y2={plotY + plotH}
        stroke="var(--graph-axis)"
        strokeWidth="1.2"
      />
      {[0, 400, 662, 1000, 1332, 1600].map((ch) => (
        <text
          key={ch}
          x={chToX(ch)}
          y="137"
          textAnchor={ch === 0 ? "start" : ch === 1600 ? "end" : "middle"}
          fontSize="8.5"
          fill="var(--muted)"
        >
          {ch === 1600 ? "1600 ch" : String(ch)}
        </text>
      ))}

      {/* Right bottom card: Currie MDA & Paired Net-Count Status */}
      <rect
        x="184"
        y="156"
        width="442"
        height="52"
        rx="6"
        fill={themeFill(mdaState)}
        stroke={adaptiveThemeStroke(mdaState)}
        strokeWidth="1.5"
      />
      <text
        x="196"
        y="174"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Currie Lc / Ld &amp; Paired Net Counts
      </text>
      <text x="196" y="194" fontSize="9.5" fill="var(--graph-text)">
        {curDone
          ? `Net: ${netCps !== null ? `${netCps.toFixed(2)} cps` : "—"} · Lc: ${lcCounts !== null ? lcCounts.toFixed(1) : "—"} · Ld: ${ldCounts !== null ? ldCounts.toFixed(1) : "—"} cts`
          : "Acquire blank + sample, then compute paired-time Currie MDA"}
      </text>

      {/* Currie MDA status badge inside SVG */}
      <rect
        x="492"
        y="163"
        width="124"
        height="38"
        rx="5"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(mdaState)}
        strokeWidth="1.5"
      />
      <text
        x="554"
        y="179"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill={themeInk(mdaState)}
      >
        {curDone && mdaBq !== null
          ? `MDA ${mdaBq.toFixed(2)} Bq`
          : "Currie MDA"}
      </text>
      <text
        x="554"
        y="194"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill={themeInk(mdaState)}
      >
        {!curDone ? "PENDING" : mdaPass ? "PASS (≤ 2.50)" : "FAIL (< MDA)"}
      </text>
    </>
  );

  return {
    heading: "Synthetic gamma MCA spectrum, dead-time & Currie MDA schematic",
    caption:
      "Displays HV bias/interlock state, MCA dead-time and pileup gauges, live √counts energy spectrum against the fixed 662 keV ROI, and paired-time Currie MDA pass/fail status.",
    badges,
    svg,
  };
}
