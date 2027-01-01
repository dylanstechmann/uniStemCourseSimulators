import {
  Component,
  Suspense,
  useCallback,
  useEffect,
  useId,
  useMemo,
  useRef,
  useState,
  type ReactNode,
  type RefObject,
} from "react";
import { api, errorMessage, isAbortError } from "../api";
import { retryableLazy } from "../retryableLazy";
import {
  benchCatalog,
  benchCategories,
  benchCategoryForProtocol,
  benchProtocolsForCourse,
  type BenchCategory,
} from "../benchCatalog";
import {
  buildBenchChecklistMarkdown,
  downloadBenchChecklistMarkdown,
} from "../benchChecklistExport";
import { getTrackCourseIds } from "../curriculumGraph";
import { downloadTextFile } from "../downloadFile";
import {
  removeHashQueryParam,
  resolveValidCourseFilter,
  stripFilterQueryParams,
} from "../filterQuery";
import HemocytometerField from "./HemocytometerField";
import { SCHEMATIC_PROTOCOLS } from "./benchSchematics/registry";
import type {
  BenchAction,
  BenchActionSpec,
  BenchParam,
  BenchParamValue,
  BenchProtocol,
  BenchProtocolSummary,
  BenchRun,
  CourseSummary,
  DegreeTrack,
} from "../types";

const PipetteBench3D = retryableLazy(() => import("./PipetteBench3D"));
const AsepticBench3D = retryableLazy(() => import("./AsepticBench3D"));
const BenchSchematic = retryableLazy(() => import("./BenchSchematic"));

type Mode = "guided" | "practice";

class OptionalSceneBoundary extends Component<
  { children: ReactNode; label?: string },
  { failed: boolean }
> {
  state = { failed: false };

  static getDerivedStateFromError() {
    return { failed: true };
  }

  render() {
    return this.state.failed ? (
      <section className="card" role="status">
        {this.props.label ?? "Optional 3D view"} unavailable. Continue using the
        action form, bench-state tables, event log and debrief below.
      </section>
    ) : (
      this.props.children
    );
  }
}

const MAX_BENCH_SEED = 2_147_483_647;
const EMPTY_COURSES: CourseSummary[] = [];

function newSeed() {
  return Math.floor(Math.random() * 2_000_000_000);
}

function parseReplaySeed(
  raw: string,
): { ok: true; seed: number | null } | { ok: false; message: string } {
  const trimmed = raw.trim();
  if (!trimmed) return { ok: true, seed: null };
  if (!/^\d+$/.test(trimmed)) {
    return {
      ok: false,
      message:
        "Enter a non-negative whole number for the replay seed (0 to 2147483647), or leave it blank for a random seed.",
    };
  }
  const parsed = Number(trimmed);
  if (!Number.isSafeInteger(parsed) || parsed > MAX_BENCH_SEED) {
    return {
      ok: false,
      message: "Replay seed must be a whole number between 0 and 2147483647.",
    };
  }
  return { ok: true, seed: parsed };
}

function CopySeedButton({ seed }: { seed: number }) {
  const [feedback, setFeedback] = useState<{
    seed: number;
    state: "idle" | "copied" | "failed";
    message: string;
  }>({ seed, state: "idle", message: "" });
  const timerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const copySeqRef = useRef(0);
  const lastMessageRef = useRef("");
  const currentSeedRef = useRef(seed);
  currentSeedRef.current = seed;
  const previousSeedRef = useRef(seed);
  const visibleFeedback =
    feedback.seed === seed
      ? feedback
      : { seed, state: "idle" as const, message: "" };

  useEffect(() => {
    if (previousSeedRef.current === seed) return;
    previousSeedRef.current = seed;
    copySeqRef.current += 1;
    setFeedback({ seed, state: "idle", message: "" });
    if (timerRef.current !== null) {
      clearTimeout(timerRef.current);
      timerRef.current = null;
    }
  }, [seed]);

  useEffect(() => {
    return () => {
      copySeqRef.current += 1;
      if (timerRef.current !== null) {
        clearTimeout(timerRef.current);
        timerRef.current = null;
      }
    };
  }, []);

  async function handleCopy() {
    const copySeed = seed;
    const seq = ++copySeqRef.current;
    if (timerRef.current !== null) {
      clearTimeout(timerRef.current);
      timerRef.current = null;
    }
    let ok = false;
    try {
      if (typeof navigator.clipboard?.writeText === "function") {
        await navigator.clipboard.writeText(String(copySeed));
        ok = true;
      }
    } catch {
      // Clipboard access denied or unavailable; fall through with ok = false.
    }
    if (copySeqRef.current !== seq || currentSeedRef.current !== copySeed) {
      return;
    }
    let message = ok ? "Copied seed" : "Copy failed";
    if (message === lastMessageRef.current) {
      message += "\u00A0";
    }
    lastMessageRef.current = message;
    setFeedback({
      seed: copySeed,
      state: ok ? "copied" : "failed",
      message,
    });
    if (timerRef.current !== null) {
      clearTimeout(timerRef.current);
    }
    timerRef.current = setTimeout(() => {
      if (copySeqRef.current === seq) {
        setFeedback({ seed: copySeed, state: "idle", message: "" });
        timerRef.current = null;
      }
    }, 2000);
  }

  return (
    <span className="copy-control">
      <button
        type="button"
        className="copy-button"
        onClick={() => void handleCopy()}
        data-copied={visibleFeedback.state === "copied" ? "" : undefined}
        data-failed={visibleFeedback.state === "failed" ? "" : undefined}
      >
        Copy seed
      </button>
      <span
        className="copy-status"
        role="status"
        aria-atomic="true"
        data-state={visibleFeedback.state}
      >
        {visibleFeedback.message}
      </span>
    </span>
  );
}

const BENCH_FORMATIVE_DISCLAIMER =
  "Formative practice only. A run is not a grade, a competency record or a certification, and it cannot train hand skills. Follow your own laboratory's procedures and supervisors at a real bench.";

function parseInitialBenchQuery(initialQuery?: string): {
  mode: Mode;
  seedInput: string;
} {
  if (!initialQuery) return { mode: "guided", seedInput: "" };
  const params = new URLSearchParams(initialQuery);
  const rawMode = params.get("mode");
  const mode: Mode =
    rawMode === "guided" || rawMode === "practice" ? rawMode : "guided";
  const rawSeed = params.get("seed");
  let seedInput = "";
  if (rawSeed !== null) {
    const parsed = parseReplaySeed(rawSeed);
    if (parsed.ok && parsed.seed !== null) {
      seedInput = String(parsed.seed);
    }
  }
  return { mode, seedInput };
}

function escapeMarkdownCell(value: string): string {
  return value.replace(/\|/g, "\\|").replace(/\r?\n/g, " ");
}

function buildDebriefMarkdown(protocol: BenchProtocol, run: BenchRun): string {
  const debrief = run.debrief;
  if (!debrief) return "";
  const resultLabel = (met: boolean | null) =>
    met === null ? "Not applicable" : met ? "Met" : "Missed";
  const lines: string[] = [
    `# Bench Practice Debrief: ${protocol.title}`,
    "",
    `- **Protocol ID:** \`${protocol.id}\` (v${run.protocol_version})`,
    `- **Replay seed:** \`${run.seed}\``,
    `- **Mode:** ${run.mode}`,
    `- **Elapsed simulated time:** ${run.clock_minutes.toFixed(1)} min`,
    "",
    `> ${BENCH_FORMATIVE_DISCLAIMER}`,
    "",
    "## Checkpoint summary",
    "",
    `${debrief.met_count} of ${debrief.applicable_count} applicable checkpoints met. Missed: ${debrief.missed.critical} critical, ${debrief.missed.major} major, ${debrief.missed.minor} minor. ${
      debrief.all_critical_met
        ? "Every critical checkpoint was met."
        : "At least one critical checkpoint was missed."
    }`,
    "",
  ];

  if (debrief.checkpoints.length > 0) {
    lines.push(
      "| Checkpoint | Severity | Result | Detail |",
      "| --- | --- | --- | --- |",
      ...debrief.checkpoints.map(
        (row) =>
          `| ${escapeMarkdownCell(row.description)} | ${escapeMarkdownCell(row.severity)} | ${resultLabel(row.met)} | ${escapeMarkdownCell(row.detail)} |`,
      ),
      "",
    );
  }

  lines.push("## What you could not see", "");
  if (debrief.revealed.length > 0) {
    lines.push(...debrief.revealed.map((item) => `- ${item}`));
  } else {
    lines.push("- None revealed.");
  }
  lines.push("");

  lines.push("## Action log", "");
  if (run.log.length > 0) {
    for (const entry of run.log) {
      const eventSummary =
        entry.events.length > 0
          ? ` — ${entry.events.map((event) => event.text).join("; ")}`
          : "";
      lines.push(
        `${entry.index + 1}. **${entry.label}** (${entry.clock_minutes.toFixed(1)} min)${eventSummary}`,
      );
    }
  } else {
    lines.push("- No actions recorded.");
  }
  if (debrief.note) {
    lines.push("", `_${debrief.note}_`);
  }
  return lines.join("\n");
}

function buildDebriefJsonPayload(protocol: BenchProtocol, run: BenchRun) {
  return {
    schema_version: "bench-debrief-v1",
    disclaimer: BENCH_FORMATIVE_DISCLAIMER,
    protocol: {
      id: protocol.id,
      title: protocol.title,
      version: run.protocol_version,
    },
    run: {
      seed: run.seed,
      mode: run.mode,
      finished: run.finished,
      clock_minutes: run.clock_minutes,
      panels: run.panels,
      log: run.log,
    },
    debrief: run.debrief,
  };
}

function CopyTextButton({
  label,
  copiedMessage,
  getText,
  resetKey,
}: {
  label: string;
  copiedMessage: string;
  getText: () => string;
  resetKey?: string | number;
}) {
  const [feedback, setFeedback] = useState<{
    resetKey: string | number | undefined;
    state: "idle" | "copied" | "failed";
    message: string;
  }>({ resetKey, state: "idle", message: "" });
  const timerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const copySeqRef = useRef(0);
  const lastMessageRef = useRef("");
  const currentResetKeyRef = useRef(resetKey);
  currentResetKeyRef.current = resetKey;
  const previousResetKeyRef = useRef(resetKey);
  const visibleFeedback =
    feedback.resetKey === resetKey
      ? feedback
      : { resetKey, state: "idle" as const, message: "" };

  useEffect(() => {
    if (previousResetKeyRef.current === resetKey) return;
    previousResetKeyRef.current = resetKey;
    copySeqRef.current += 1;
    setFeedback({ resetKey, state: "idle", message: "" });
    if (timerRef.current !== null) {
      clearTimeout(timerRef.current);
      timerRef.current = null;
    }
  }, [resetKey]);

  useEffect(() => {
    return () => {
      copySeqRef.current += 1;
      if (timerRef.current !== null) {
        clearTimeout(timerRef.current);
        timerRef.current = null;
      }
    };
  }, []);

  async function handleCopy() {
    const copyResetKey = resetKey;
    const seq = ++copySeqRef.current;
    if (timerRef.current !== null) {
      clearTimeout(timerRef.current);
      timerRef.current = null;
    }
    let ok = false;
    try {
      if (typeof navigator.clipboard?.writeText === "function") {
        await navigator.clipboard.writeText(getText());
        ok = true;
      }
    } catch {
      // Clipboard access denied or unavailable; fall through with ok = false.
    }
    if (
      copySeqRef.current !== seq ||
      currentResetKeyRef.current !== copyResetKey
    ) {
      return;
    }
    let message = ok ? copiedMessage : "Copy failed";
    if (message === lastMessageRef.current) {
      message += "\u00A0";
    }
    lastMessageRef.current = message;
    setFeedback({
      resetKey: copyResetKey,
      state: ok ? "copied" : "failed",
      message,
    });
    if (timerRef.current !== null) {
      clearTimeout(timerRef.current);
    }
    timerRef.current = setTimeout(() => {
      if (copySeqRef.current === seq) {
        setFeedback({ resetKey: copyResetKey, state: "idle", message: "" });
        timerRef.current = null;
      }
    }, 2000);
  }

  return (
    <span className="copy-control">
      <button
        type="button"
        className="copy-button"
        onClick={() => void handleCopy()}
        data-copied={visibleFeedback.state === "copied" ? "" : undefined}
        data-failed={visibleFeedback.state === "failed" ? "" : undefined}
      >
        {label}
      </button>
      <span
        className="copy-status"
        aria-live="polite"
        aria-atomic="true"
        data-state={visibleFeedback.state}
      >
        {visibleFeedback.message}
      </span>
    </span>
  );
}

function initialValue(param: BenchParam): BenchParamValue {
  if (param.type === "boolean") return false;
  if (param.type === "choice") return param.options?.[0]?.value ?? "";
  return "";
}

function hasLinkedBenchProtocols(courseId: string): boolean {
  return benchProtocolsForCourse(courseId).length > 0;
}

export function BenchPractice({
  protocolId,
  initialQuery,
  courses = EMPTY_COURSES,
  degreeTracks = [],
  initialTrackId,
  courseFilter,
}: {
  protocolId?: string;
  initialQuery?: string;
  courses?: CourseSummary[];
  degreeTracks?: DegreeTrack[];
  initialTrackId?: string;
  courseFilter?: string | null;
}) {
  const initialMatchedTrack = initialTrackId
    ? degreeTracks.find((track) => track.id === initialTrackId)
    : undefined;
  const validCourseFilterProp = useMemo(
    () =>
      resolveValidCourseFilter(courseFilter, courses, hasLinkedBenchProtocols),
    [courseFilter, courses],
  );
  const [protocols, setProtocols] = useState<BenchProtocolSummary[]>([]);
  const [category, setCategory] = useState<BenchCategory | "all">("all");
  const [query, setQuery] = useState("");
  const [selectedTrackId, setSelectedTrackId] = useState(
    () => initialMatchedTrack?.id ?? "all",
  );
  const [activeCourseFilter, setActiveCourseFilter] = useState<string | null>(
    () => validCourseFilterProp,
  );
  const [selectedProtocolId, setSelectedProtocolId] = useState<string | null>(
    () => protocolId ?? null,
  );
  const lastAppliedCourseFilterRef = useRef<string | null>(
    validCourseFilterProp,
  );
  const lastAppliedInitialTrackRef = useRef<string | undefined>(
    initialMatchedTrack?.id,
  );
  const lastProtocolIdPropRef = useRef<string | undefined>(protocolId);
  const selectedProtocolIdRef = useRef<string | null>(selectedProtocolId);
  selectedProtocolIdRef.current = selectedProtocolId;
  const [pendingFocusProtocolId, setPendingFocusProtocolId] = useState<
    string | null
  >(null);
  const [error, setError] = useState("");
  const [protocolsErrorCount, setProtocolsErrorCount] = useState(0);
  const [protocolsRetryKey, setProtocolsRetryKey] = useState(0);
  const [protocolsRetrying, setProtocolsRetrying] = useState(false);
  const protocolsRetryingRef = useRef(false);
  const pendingProtocolsRetryFocusRef = useRef(false);
  const protocolsRetryButtonRef = useRef<HTMLButtonElement>(null);
  const pageHeadingRef = useRef<HTMLHeadingElement>(null);
  const searchId = useId();
  const trackSelectId = useId();
  const searchInputRef = useRef<HTMLInputElement>(null);
  const trackSelectRef = useRef<HTMLSelectElement>(null);
  const activeHeadingRef = useRef<HTMLElement>(null);
  const handleHeadingFocused = useCallback(() => {
    setPendingFocusProtocolId(null);
  }, []);

  useEffect(() => {
    if (lastAppliedCourseFilterRef.current === validCourseFilterProp) {
      return;
    }
    lastAppliedCourseFilterRef.current = validCourseFilterProp;
    setActiveCourseFilter(validCourseFilterProp);
  }, [validCourseFilterProp]);

  useEffect(() => {
    if (lastProtocolIdPropRef.current === protocolId) return;
    lastProtocolIdPropRef.current = protocolId;
    if (protocolId) {
      if (
        selectedProtocolIdRef.current &&
        selectedProtocolIdRef.current !== protocolId
      ) {
        setPendingFocusProtocolId(protocolId);
      }
      setSelectedProtocolId(protocolId);
    }
  }, [protocolId]);

  useEffect(() => {
    if (!initialTrackId) {
      if (lastAppliedInitialTrackRef.current !== undefined) {
        lastAppliedInitialTrackRef.current = undefined;
        setSelectedTrackId("all");
      }
      return;
    }
    const matched = degreeTracks.find((track) => track.id === initialTrackId);
    if (!matched) return;
    if (lastAppliedInitialTrackRef.current === matched.id) return;
    lastAppliedInitialTrackRef.current = matched.id;
    setSelectedTrackId(matched.id);
  }, [initialTrackId, degreeTracks]);

  useEffect(() => {
    const controller = new AbortController();
    api
      .benchProtocols({ signal: controller.signal })
      .then((items) => {
        if (!controller.signal.aborted) {
          const active = document.activeElement;
          const shouldRestoreFocus =
            pendingProtocolsRetryFocusRef.current &&
            (!active ||
              active === document.body ||
              active === protocolsRetryButtonRef.current);
          pendingProtocolsRetryFocusRef.current = false;
          protocolsRetryingRef.current = false;
          setProtocols(items);
          setError("");
          setProtocolsRetrying(false);
          if (shouldRestoreFocus) {
            pageHeadingRef.current?.focus();
          }
        }
      })
      .catch((reason) => {
        if (!controller.signal.aborted && !isAbortError(reason)) {
          pendingProtocolsRetryFocusRef.current = false;
          protocolsRetryingRef.current = false;
          setError(errorMessage(reason));
          setProtocolsErrorCount((count) => count + 1);
          setProtocolsRetrying(false);
        }
      });
    return () => {
      controller.abort();
      protocolsRetryingRef.current = false;
    };
  }, [protocolsRetryKey]);
  const courseIdsByProtocol = useMemo(
    () => new Map(benchCatalog.map((meta) => [meta.id, meta.courseIds])),
    [],
  );
  const courseTitlesById = useMemo(
    () => new Map(courses.map((course) => [course.id, course.title])),
    [courses],
  );
  const courseProtocolIdSet = useMemo(
    () =>
      activeCourseFilter
        ? new Set(
            benchProtocolsForCourse(activeCourseFilter).map((item) => item.id),
          )
        : null,
    [activeCourseFilter],
  );
  const activeCourseTitle = activeCourseFilter
    ? (courseTitlesById.get(activeCourseFilter) ?? activeCourseFilter)
    : null;
  const courseProtocolCount = useMemo(
    () =>
      courseProtocolIdSet
        ? protocols.filter((item) => courseProtocolIdSet.has(item.id)).length
        : 0,
    [courseProtocolIdSet, protocols],
  );
  const trackCourseSets = useMemo(
    () =>
      new Map(
        degreeTracks.map((track) => [
          track.id,
          new Set(getTrackCourseIds(track)),
        ]),
      ),
    [degreeTracks],
  );
  const trackProtocolCounts = useMemo(
    () =>
      new Map(
        degreeTracks.map((track) => {
          const trackCourseIds = trackCourseSets.get(track.id) ?? new Set();
          const count = protocols.filter((item) => {
            const courseIds = courseIdsByProtocol.get(item.id) ?? [];
            return courseIds.some((cid) => trackCourseIds.has(cid));
          }).length;
          return [track.id, count];
        }),
      ),
    [degreeTracks, trackCourseSets, protocols, courseIdsByProtocol],
  );
  const selectedTrack = useMemo(
    () => degreeTracks.find((track) => track.id === selectedTrackId) ?? null,
    [degreeTracks, selectedTrackId],
  );
  const selectedTrackCourseIds = selectedTrack
    ? (trackCourseSets.get(selectedTrack.id) ?? null)
    : null;
  const selectedTrackProtocolCount = selectedTrack
    ? (trackProtocolCounts.get(selectedTrack.id) ?? 0)
    : 0;
  const normalizedQuery = query.trim().toLowerCase();
  const visibleProtocols = useMemo(
    () =>
      protocols.filter((item) => {
        if (
          category !== "all" &&
          benchCategoryForProtocol(item.id) !== category
        ) {
          return false;
        }
        if (courseProtocolIdSet && !courseProtocolIdSet.has(item.id)) {
          return false;
        }
        const courseIds = courseIdsByProtocol.get(item.id) ?? [];
        if (
          selectedTrackCourseIds &&
          !courseIds.some((cid) => selectedTrackCourseIds.has(cid))
        ) {
          return false;
        }
        if (!normalizedQuery) return true;
        const haystack = [
          item.title,
          item.summary,
          item.id,
          ...courseIds,
          ...courseIds.map((id) => courseTitlesById.get(id) ?? ""),
        ]
          .join(" ")
          .toLowerCase();
        return haystack.includes(normalizedQuery);
      }),
    [
      protocols,
      category,
      courseProtocolIdSet,
      selectedTrackCourseIds,
      normalizedQuery,
      courseIdsByProtocol,
      courseTitlesById,
    ],
  );
  const scopedProtocols = useMemo(
    () =>
      protocols.filter((item) => {
        if (courseProtocolIdSet && !courseProtocolIdSet.has(item.id)) {
          return false;
        }
        const courseIds = courseIdsByProtocol.get(item.id) ?? [];
        if (
          selectedTrackCourseIds &&
          !courseIds.some((cid) => selectedTrackCourseIds.has(cid))
        ) {
          return false;
        }
        return true;
      }),
    [
      protocols,
      courseProtocolIdSet,
      selectedTrackCourseIds,
      courseIdsByProtocol,
    ],
  );
  const scopedProtocolIdSet = useMemo(
    () => new Set(scopedProtocols.map((item) => item.id)),
    [scopedProtocols],
  );

  useEffect(() => {
    if (protocols.length === 0) return;
    if (activeCourseFilter || selectedTrackCourseIds) {
      if (scopedProtocols.length === 0) return;
      setSelectedProtocolId((current) =>
        current && scopedProtocolIdSet.has(current)
          ? current
          : scopedProtocols[0].id,
      );
      return;
    }
    setSelectedProtocolId((current) => {
      if (current && protocols.some((item) => item.id === current)) {
        return current;
      }
      return protocols[0]?.id ?? null;
    });
  }, [
    protocols,
    activeCourseFilter,
    selectedTrackCourseIds,
    scopedProtocols,
    scopedProtocolIdSet,
  ]);

  const selected =
    ((activeCourseFilter || selectedTrackCourseIds) &&
    scopedProtocols.length > 0 &&
    (!selectedProtocolId || !scopedProtocolIdSet.has(selectedProtocolId))
      ? scopedProtocols[0]
      : protocols.find((item) => item.id === selectedProtocolId) ||
        scopedProtocols[0]) || protocols[0];
  const runnerQuery = useMemo(
    () => stripFilterQueryParams(initialQuery),
    [initialQuery],
  );
  const selectedRelatedCourses = useMemo(() => {
    if (!selected) return [];
    const ids = courseIdsByProtocol.get(selected.id) ?? [];
    return ids
      .map((id) => courses.find((course) => course.id === id))
      .filter((course): course is CourseSummary => Boolean(course));
  }, [selected, courseIdsByProtocol, courses]);
  const availableCategories = benchCategories.filter((cat) =>
    protocols.some((item) => benchCategoryForProtocol(item.id) === cat.id),
  );
  const selectedInVisible =
    !selected || visibleProtocols.some((item) => item.id === selected.id);
  const activeCategoryLabel =
    category === "all"
      ? "All protocols"
      : (benchCategories.find((item) => item.id === category)?.label ??
        category);

  function focusActiveProtocolHeading() {
    if (activeHeadingRef.current) {
      activeHeadingRef.current.focus();
      activeHeadingRef.current.scrollIntoView?.();
    } else if (selected) {
      setPendingFocusProtocolId(selected.id);
    }
  }

  function handleClearFilters() {
    setQuery("");
    setCategory("all");
    if (activeCourseFilter) {
      setActiveCourseFilter(null);
      removeHashQueryParam("course", "/bench", selected?.id);
    }
    if (selectedTrack) {
      setSelectedTrackId("all");
      removeHashQueryParam("track", "/bench", selected?.id);
    }
    searchInputRef.current?.focus();
  }
  return (
    <>
      <span className="eyebrow">Rehearse · decide · debrief</span>
      <h1 ref={pageHeadingRef} tabIndex={-1}>
        Bench practice
      </h1>
      <p className="lead">
        Rehearse real laboratory procedures before doing them at a bench. Choose
        each action yourself; the simulation keeps track of what a real bench
        would, including what you cannot see.
      </p>
      <p className="notice">
        Formative practice only. A run is not a grade, a competency record or a
        certification, and it cannot train hand skills. Follow your own
        laboratory&apos;s procedures and supervisors at a real bench.
      </p>
      {error && (
        <div className="error">
          <p key={protocolsErrorCount} role="alert">
            {error}
          </p>
          <button
            ref={protocolsRetryButtonRef}
            type="button"
            aria-disabled={protocolsRetrying}
            onClick={() => {
              if (protocolsRetrying || protocolsRetryingRef.current) return;
              protocolsRetryingRef.current = true;
              pendingProtocolsRetryFocusRef.current = true;
              setProtocolsRetrying(true);
              setProtocolsRetryKey((count) => count + 1);
            }}
          >
            {protocolsRetrying ? "Retrying…" : "Retry"}
          </button>
        </div>
      )}
      {protocols.length > 0 && (
        <search
          className={`bench-search${degreeTracks.length > 0 ? " has-track-filter" : ""}`}
          aria-label="Search bench protocols"
        >
          <div className="filter-field">
            <label htmlFor={searchId}>Search bench protocols</label>
            <input
              ref={searchInputRef}
              id={searchId}
              type="search"
              value={query}
              onChange={(event) => setQuery(event.target.value)}
              placeholder="e.g. pipette, HPLC, bioreactor, or cell-biology"
            />
          </div>
          {degreeTracks.length > 0 && (
            <div className="track-select-filter">
              <label htmlFor={trackSelectId}>Degree track</label>
              <select
                ref={trackSelectRef}
                id={trackSelectId}
                value={selectedTrackId}
                onChange={(event) => setSelectedTrackId(event.target.value)}
              >
                <option value="all">All degree tracks</option>
                {degreeTracks.map((track) => {
                  const count = trackProtocolCounts.get(track.id) ?? 0;
                  return (
                    <option key={track.id} value={track.id}>
                      {track.title} ({count}{" "}
                      {count === 1 ? "bench lab" : "bench labs"})
                    </option>
                  );
                })}
              </select>
            </div>
          )}
        </search>
      )}
      {availableCategories.length > 1 && (
        <div
          className="tool-category-filters"
          role="group"
          aria-label="Filter bench protocols by domain"
        >
          <button
            type="button"
            aria-pressed={category === "all"}
            onClick={() => setCategory("all")}
          >
            All protocols ({protocols.length})
          </button>
          {availableCategories.map((cat) => {
            const count = protocols.filter(
              (item) => benchCategoryForProtocol(item.id) === cat.id,
            ).length;
            return (
              <button
                key={cat.id}
                type="button"
                aria-pressed={category === cat.id}
                onClick={() => setCategory(cat.id)}
              >
                {cat.label} ({count})
              </button>
            );
          })}
        </div>
      )}
      {protocols.length > 0 && activeCourseFilter && (
        <div
          className="notice track-filter-banner course-filter-banner"
          role="status"
        >
          <p>
            Filtered to course: <strong>{activeCourseTitle}</strong> (
            {courseProtocolCount}{" "}
            {courseProtocolCount === 1 ? "bench lab" : "bench labs"})
          </p>
          <div className="track-filter-banner-actions">
            <a href={`#/course/${encodeURIComponent(activeCourseFilter)}`}>
              Back to course
            </a>
            <button
              type="button"
              onClick={() => {
                setActiveCourseFilter(null);
                removeHashQueryParam("course", "/bench", selected?.id);
                searchInputRef.current?.focus();
              }}
            >
              Show all bench labs
            </button>
          </div>
        </div>
      )}
      {protocols.length > 0 && selectedTrack && (
        <div className="notice track-filter-banner" role="status">
          <p>
            Filtered to degree track: <strong>{selectedTrack.title}</strong> (
            {selectedTrackProtocolCount}{" "}
            {selectedTrackProtocolCount === 1 ? "bench lab" : "bench labs"})
          </p>
          <div className="track-filter-banner-actions">
            <a href={`#/courses?track=${encodeURIComponent(selectedTrack.id)}`}>
              View track in catalog
            </a>
            <button
              type="button"
              onClick={() => {
                setSelectedTrackId("all");
                removeHashQueryParam("track", "/bench", selected?.id);
                (trackSelectRef.current ?? searchInputRef.current)?.focus();
              }}
            >
              Clear track filter
            </button>
          </div>
        </div>
      )}
      {visibleProtocols.length > 0 && (
        <>
          <a
            className="skip-inline-link"
            href="#active-bench-protocol"
            onClick={(event) => {
              event.preventDefault();
              focusActiveProtocolHeading();
            }}
          >
            Skip to active protocol
          </a>
          <nav
            className="tabs study-tool-navigation"
            aria-label="Bench protocols"
          >
            {visibleProtocols.map((item) => {
              const linkParams = new URLSearchParams();
              if (activeCourseFilter) {
                linkParams.set("course", activeCourseFilter);
              }
              if (selectedTrack) {
                linkParams.set("track", selectedTrack.id);
              }
              const linkQuery = linkParams.toString();
              return (
                <a
                  key={item.id}
                  href={`#/bench/${encodeURIComponent(item.id)}${linkQuery ? `?${linkQuery}` : ""}`}
                  aria-current={selected?.id === item.id ? "page" : undefined}
                >
                  {item.title}
                </a>
              );
            })}
          </nav>
        </>
      )}
      {protocols.length > 0 && visibleProtocols.length === 0 && (
        <div className="empty-filter-state">
          <p className="muted" role="status">
            No bench protocols match{" "}
            {normalizedQuery ? `“${query.trim()}”` : "the current filter"}
            {activeCourseTitle ? ` in ${activeCourseTitle}` : ""}
            {selectedTrack ? ` in ${selectedTrack.title}` : ""}
            {category !== "all" ? ` in ${activeCategoryLabel}` : ""}. Clear the
            search or switch categories to browse all {protocols.length}{" "}
            protocols.
          </p>
          <button
            type="button"
            className="catalog-clear-filters"
            onClick={handleClearFilters}
          >
            Clear filters
          </button>
        </div>
      )}
      {visibleProtocols.length > 0 && !selectedInVisible && selected && (
        <p className="muted" role="status">
          Showing {visibleProtocols.length} protocol
          {visibleProtocols.length === 1 ? "" : "s"}
          {activeCourseTitle ? ` in ${activeCourseTitle}` : ""}
          {selectedTrack ? ` in ${selectedTrack.title}` : ""}
          {category !== "all" ? ` in ${activeCategoryLabel}` : ""}
          {normalizedQuery ? ` matching “${query.trim()}”` : ""}. Select a
          protocol above to switch from {selected.title}.
        </p>
      )}
      {selected && (
        <ProtocolRunner
          key={`${selected.id}:${runnerQuery}`}
          id={selected.id}
          initialQuery={runnerQuery}
          headingRef={activeHeadingRef}
          shouldFocusHeading={pendingFocusProtocolId === selected.id}
          onHeadingFocused={handleHeadingFocused}
        />
      )}
      {selectedRelatedCourses.length > 0 && (
        <section className="card" aria-labelledby="bench-related-courses">
          <h2 id="bench-related-courses">Related courses</h2>
          <ul>
            {selectedRelatedCourses.map((course) => (
              <li key={course.id}>
                <a href={`#/course/${encodeURIComponent(course.id)}`}>
                  {course.title}
                </a>
              </li>
            ))}
          </ul>
        </section>
      )}
    </>
  );
}

function ProtocolRunner({
  id,
  initialQuery,
  headingRef,
  shouldFocusHeading,
  onHeadingFocused,
}: {
  id: string;
  initialQuery?: string;
  headingRef?: RefObject<HTMLElement | null>;
  shouldFocusHeading?: boolean;
  onHeadingFocused?: () => void;
}) {
  const [initialParams] = useState(() => parseInitialBenchQuery(initialQuery));
  const [protocol, setProtocol] = useState<BenchProtocol | null>(null);
  const [mode, setMode] = useState<Mode>(initialParams.mode);
  const [seedInput, setSeedInput] = useState(initialParams.seedInput);
  const [session, setSession] = useState<{
    actions: BenchAction[];
    run: BenchRun;
    generation: number;
  } | null>(null);
  const [error, setError] = useState("");
  const [protocolErrorCount, setProtocolErrorCount] = useState(0);
  const [protocolRetryKey, setProtocolRetryKey] = useState(0);
  const [protocolRetrying, setProtocolRetrying] = useState(false);
  const [checklistFeedback, setChecklistFeedback] = useState<{
    state: "idle" | "downloaded" | "failed";
    message: string;
  }>({ state: "idle", message: "" });
  const [busy, setBusy] = useState(false);
  const busyRef = useRef(false);
  const lastChecklistMessageRef = useRef("");
  const replayAbortRef = useRef<AbortController | null>(null);
  const protocolRetryingRef = useRef(false);
  const retryFocusHeadingRef = useRef(false);
  const protocolRetryButtonRef = useRef<HTMLButtonElement>(null);
  const protocolErrorContainerRef = useRef<HTMLDivElement | null>(null);
  const modeId = useId();
  const seedId = useId();
  const run = session?.run ?? null;
  const actions = session?.actions ?? [];
  const assignHeadingRef = useCallback(
    (node: HTMLElement | null) => {
      if (headingRef) {
        headingRef.current = node;
      }
    },
    [headingRef],
  );
  const assignErrorContainerRef = useCallback(
    (node: HTMLDivElement | null) => {
      protocolErrorContainerRef.current = node;
      if (headingRef) {
        headingRef.current = node;
      }
    },
    [headingRef],
  );

  useEffect(() => {
    setChecklistFeedback({ state: "idle", message: "" });
    lastChecklistMessageRef.current = "";
  }, [id]);

  useEffect(() => {
    const controller = new AbortController();
    api
      .benchProtocol(id, { signal: controller.signal })
      .then((data) => {
        if (!controller.signal.aborted) {
          if (retryFocusHeadingRef.current) {
            const active = document.activeElement;
            const shouldFocusAfterRetry =
              !active ||
              active === document.body ||
              active === protocolRetryButtonRef.current ||
              active === protocolErrorContainerRef.current ||
              active === headingRef?.current;
            if (!shouldFocusAfterRetry) {
              retryFocusHeadingRef.current = false;
            }
          }
          protocolRetryingRef.current = false;
          setProtocol(data);
          setError("");
          setProtocolRetrying(false);
        }
      })
      .catch((reason) => {
        if (!controller.signal.aborted && !isAbortError(reason)) {
          retryFocusHeadingRef.current = false;
          protocolRetryingRef.current = false;
          setError(errorMessage(reason));
          setProtocolErrorCount((count) => count + 1);
          setProtocolRetrying(false);
        }
      });
    return () => {
      controller.abort();
      replayAbortRef.current?.abort();
      replayAbortRef.current = null;
      protocolRetryingRef.current = false;
      busyRef.current = false;
      setBusy(false);
    };
  }, [id, protocolRetryKey, headingRef]);

  const loadingHadFocusRef = useRef(false);

  useEffect(() => {
    if (
      (protocol || error) &&
      (shouldFocusHeading ||
        loadingHadFocusRef.current ||
        (Boolean(protocol) && retryFocusHeadingRef.current))
    ) {
      loadingHadFocusRef.current = false;
      retryFocusHeadingRef.current = false;
      headingRef?.current?.focus();
      if (shouldFocusHeading) {
        onHeadingFocused?.();
      }
    }
  }, [protocol, error, shouldFocusHeading, headingRef, onHeadingFocused]);

  async function submit(
    next: BenchAction[],
    restart?: { seed: number; mode: Mode },
  ) {
    if (busy || busyRef.current) return;
    const request = restart ?? run;
    if (!request) return;
    replayAbortRef.current?.abort();
    const controller = new AbortController();
    replayAbortRef.current = controller;
    busyRef.current = true;
    setBusy(true);
    setError("");
    try {
      const result = await api.benchReplay(
        id,
        request.seed,
        request.mode,
        next,
        { signal: controller.signal },
      );
      if (controller.signal.aborted) return;
      setSession((previous) => ({
        run: result,
        actions: next,
        generation: (previous?.generation ?? 0) + (restart ? 1 : 0),
      }));
    } catch (reason) {
      if (controller.signal.aborted || isAbortError(reason)) {
        return;
      }
      setError(errorMessage(reason));
    } finally {
      if (replayAbortRef.current === controller) {
        replayAbortRef.current = null;
        busyRef.current = false;
        setBusy(false);
      }
    }
  }

  function handleDownloadChecklist() {
    if (!protocol) return;
    const markdown = buildBenchChecklistMarkdown(protocol);
    const ok = downloadBenchChecklistMarkdown(protocol, markdown);
    let message = ok ? "Downloaded checklist." : "Download failed";
    if (message === lastChecklistMessageRef.current) {
      message += "\u00A0";
    }
    lastChecklistMessageRef.current = message;
    setChecklistFeedback({
      state: ok ? "downloaded" : "failed",
      message,
    });
  }

  function start() {
    const parsed = parseReplaySeed(seedInput);
    if (!parsed.ok) {
      setError(parsed.message);
      return;
    }
    void submit([], { seed: parsed.seed ?? newSeed(), mode });
  }

  if (!protocol) {
    return error ? (
      <div
        id="active-bench-protocol"
        ref={assignErrorContainerRef}
        tabIndex={-1}
        className="error"
      >
        <p key={protocolErrorCount} role="alert">
          {error}
        </p>
        <button
          ref={protocolRetryButtonRef}
          type="button"
          aria-disabled={protocolRetrying}
          onClick={() => {
            if (protocolRetrying || protocolRetryingRef.current) return;
            protocolRetryingRef.current = true;
            retryFocusHeadingRef.current = true;
            setProtocolRetrying(true);
            setProtocolRetryKey((count) => count + 1);
          }}
        >
          {protocolRetrying ? "Retrying…" : "Retry"}
        </button>
      </div>
    ) : (
      <p
        id="active-bench-protocol"
        ref={assignHeadingRef}
        tabIndex={-1}
        role="status"
        onFocus={() => {
          loadingHadFocusRef.current = true;
        }}
        onBlur={(event) => {
          if (event.currentTarget.isConnected) {
            loadingHadFocusRef.current = false;
          }
        }}
      >
        Loading protocol…
      </p>
    );
  }

  return (
    <section className="bench" aria-labelledby="active-bench-protocol">
      <div className="card">
        <h2 id="active-bench-protocol" ref={assignHeadingRef} tabIndex={-1}>
          {protocol.title}
        </h2>
        <p>{protocol.summary}</p>
        <p>
          <strong>Scenario.</strong> {protocol.scenario}
        </p>
        <div className="bench-protocol-actions">
          <button
            type="button"
            className="copy-button"
            onClick={handleDownloadChecklist}
            data-downloaded={
              checklistFeedback.state === "downloaded" ? "" : undefined
            }
            data-failed={checklistFeedback.state === "failed" ? "" : undefined}
          >
            Download checklist (.md)
          </button>
          <span
            className="copy-status"
            aria-live="polite"
            aria-atomic="true"
            data-state={checklistFeedback.state}
          >
            {checklistFeedback.message}
          </span>
        </div>
        <div className="bench-start">
          <label htmlFor={modeId}>
            Mode{" "}
            <select
              id={modeId}
              value={mode}
              disabled={busy || (run !== null && !run.finished)}
              onChange={(event) => setMode(event.target.value as Mode)}
            >
              <option value="guided">
                Guided: steps shown, mistakes flagged
              </option>
              <option value="practice">
                Practice: no prompts, consequences appear later
              </option>
            </select>
          </label>
          <label htmlFor={seedId} className="bench-seed-field">
            Replay seed (optional)
            <input
              id={seedId}
              type="text"
              inputMode="numeric"
              autoComplete="off"
              spellCheck={false}
              value={seedInput}
              disabled={busy}
              onChange={(event) => setSeedInput(event.target.value)}
              placeholder="Blank = random seed"
            />
          </label>
          <button
            type="button"
            className="primary"
            onClick={start}
            disabled={busy}
          >
            {run ? "Start a new run" : "Start run"}
          </button>
        </div>
        {run && (
          <div className="bench-run-meta">
            <span className="bench-seed-display">
              Seed: <code>{run.seed}</code>
            </span>
            <CopySeedButton seed={run.seed} />
            <CopyTextButton
              label="Copy replay link"
              copiedMessage="Copied replay link"
              resetKey={`${id}:${run.seed}:${run.mode}`}
              getText={() => {
                const params = new URLSearchParams({
                  seed: String(run.seed),
                  mode: run.mode,
                });
                return `${window.location.origin}${window.location.pathname}#/bench/${encodeURIComponent(id)}?${params.toString()}`;
              }}
            />
          </div>
        )}
      </div>

      {error && (
        <p className="error" role="alert">
          {error}
        </p>
      )}

      {run && id === "micropipette-gravimetric-verification" && (
        <OptionalSceneBoundary>
          <Suspense
            fallback={
              <section className="card" role="status">
                Loading the optional 3D bench…
              </section>
            }
          >
            <PipetteBench3D run={run} />
          </Suspense>
        </OptionalSceneBoundary>
      )}

      {run && id === "aseptic-medium-change-with-hidden-contamination" && (
        <OptionalSceneBoundary>
          <Suspense
            fallback={
              <section className="card" role="status">
                Loading the optional 3D cabinet…
              </section>
            }
          >
            <AsepticBench3D panels={run.panels} />
          </Suspense>
        </OptionalSceneBoundary>
      )}

      {run && id === "hemocytometer-cell-count-viability" && (
        <HemocytometerField
          run={run}
          busy={busy}
          onAct={(action) => void submit([...actions, action])}
        />
      )}

      {run && SCHEMATIC_PROTOCOLS.has(id) && (
        <OptionalSceneBoundary label="Optional bench schematic">
          <Suspense
            fallback={
              <section
                className="card bench-schematic bench-schematic-fallback"
                role="status"
              >
                Loading bench schematic…
              </section>
            }
          >
            <BenchSchematic run={run} />
          </Suspense>
        </OptionalSceneBoundary>
      )}

      {run && (
        <div className="bench-grid">
          <div>
            {run.guidance && (
              <section className="card">
                <h3>Procedure</h3>
                <ol>
                  {run.guidance.map((step) => (
                    <li key={step}>{step}</li>
                  ))}
                </ol>
              </section>
            )}
            <section className="card" aria-live="polite">
              <h3>
                Bench state{" "}
                <span className="muted">
                  (clock {run.clock_minutes.toFixed(1)} min)
                </span>
              </h3>
              {run.panels.map((panel) => (
                <div
                  key={panel.title}
                  className="table-scroll"
                  role="region"
                  aria-label={`${panel.title} bench state`}
                  tabIndex={0}
                >
                  <table className="bench-panel">
                    <caption>{panel.title}</caption>
                    <tbody>
                      {panel.rows.map(([label, value], index) => (
                        <tr key={`${label}:${index}`}>
                          <th scope="row">{label}</th>
                          <td>{value}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              ))}
            </section>
          </div>
          <div>
            {!run.finished ? (
              <ActionForm
                key={session?.generation}
                specs={protocol.actions}
                busy={busy}
                onAct={(action) => void submit([...actions, action])}
              />
            ) : (
              <Debrief protocol={protocol} run={run} />
            )}
            {run.mode === "guided" && actions.length > 0 && !run.finished && (
              <button
                type="button"
                onClick={() => void submit(actions.slice(0, -1))}
                disabled={busy}
              >
                Undo last action
              </button>
            )}
            <RunLog run={run} />
          </div>
        </div>
      )}

      <section className="card">
        <h3>Limits of this simulation</h3>
        <ul>
          {protocol.limitations.map((item) => (
            <li key={item}>{item}</li>
          ))}
        </ul>
        <p className="muted">
          Sources:{" "}
          {protocol.sources
            .map((source) => `${source.source_id} (${source.use})`)
            .join("; ")}
          . Listed in the source registry.
        </p>
      </section>
    </section>
  );
}

function ActionForm({
  specs,
  busy,
  onAct,
}: {
  specs: BenchActionSpec[];
  busy: boolean;
  onAct: (action: BenchAction) => void;
}) {
  const [name, setName] = useState(specs[0].name);
  const spec = specs.find((item) => item.name === name) || specs[0];
  const [values, setValues] = useState<Record<string, BenchParamValue>>(() =>
    Object.fromEntries(spec.params.map((p) => [p.name, initialValue(p)])),
  );
  const [problem, setProblem] = useState("");

  function choose(next: string) {
    const nextSpec = specs.find((item) => item.name === next) || specs[0];
    setName(next);
    setProblem("");
    setValues(
      Object.fromEntries(nextSpec.params.map((p) => [p.name, initialValue(p)])),
    );
  }

  return (
    <form
      className="card bench-action"
      noValidate
      onSubmit={(event) => {
        event.preventDefault();
        const params: Record<string, BenchParamValue> = {};
        for (const param of spec.params) {
          const value = values[param.name];
          if (param.type === "number" || param.type === "integer") {
            const number = Number(value);
            if (value === "" || !Number.isFinite(number)) {
              setProblem(`Enter a number for ${param.label.toLowerCase()}.`);
              return;
            }
            params[param.name] = number;
          } else {
            params[param.name] = value;
          }
        }
        setProblem("");
        onAct({ name: spec.name, params });
      }}
    >
      <h3>Next action</h3>
      <label>
        Action{" "}
        <select value={name} onChange={(event) => choose(event.target.value)}>
          {specs.map((item) => (
            <option key={item.name} value={item.name}>
              {item.label}
            </option>
          ))}
        </select>
      </label>
      {spec.params.map((param) => (
        <ParamInput
          key={`${spec.name}:${param.name}`}
          param={param}
          value={values[param.name]}
          onChange={(value) => setValues({ ...values, [param.name]: value })}
        />
      ))}
      {problem && (
        <p className="error" role="alert">
          {problem}
        </p>
      )}
      <button className="primary" type="submit" disabled={busy}>
        Do it
      </button>
    </form>
  );
}

function ParamInput({
  param,
  value,
  onChange,
}: {
  param: BenchParam;
  value: BenchParamValue;
  onChange: (value: BenchParamValue) => void;
}) {
  if (param.type === "boolean") {
    return (
      <label className="choice">
        <input
          type="checkbox"
          checked={value === true}
          onChange={(event) => onChange(event.target.checked)}
        />{" "}
        {param.label}
      </label>
    );
  }
  if (param.type === "choice") {
    return (
      <label>
        {param.label}{" "}
        <select
          value={String(value)}
          onChange={(event) => onChange(event.target.value)}
        >
          {param.options?.map((option) => (
            <option key={option.value} value={option.value}>
              {option.label}
            </option>
          ))}
        </select>
      </label>
    );
  }
  return (
    <label>
      {param.label}
      {param.unit ? ` (${param.unit})` : ""}{" "}
      <input
        type={param.type === "identifier" ? "text" : "number"}
        inputMode={param.type === "identifier" ? "text" : "decimal"}
        step={param.type === "integer" ? 1 : "any"}
        min={param.min}
        max={param.max}
        maxLength={param.type === "identifier" ? 32 : undefined}
        pattern={param.type === "identifier" ? "[A-Za-z0-9_-]+" : undefined}
        required={param.type === "identifier"}
        value={String(value)}
        onChange={(event) => onChange(event.target.value)}
      />
    </label>
  );
}

function RunLog({ run }: { run: BenchRun }) {
  if (!run.log.length) return null;
  return (
    <section className="card">
      <h3>What happened</h3>
      <ol reversed className="bench-log">
        {[...run.log].reverse().map((entry) => (
          <li key={entry.index}>
            <strong>{entry.label}</strong>{" "}
            <span className="muted">
              at {entry.clock_minutes.toFixed(1)} min
            </span>
            <ul>
              {entry.events.map((event, index) => (
                <li key={index} className={`bench-event-${event.kind}`}>
                  {event.kind === "warning" ? "Check: " : ""}
                  {event.kind === "consequence" ? "Result: " : ""}
                  {event.text}
                </li>
              ))}
            </ul>
          </li>
        ))}
      </ol>
    </section>
  );
}

function Debrief({
  protocol,
  run,
}: {
  protocol: BenchProtocol;
  run: BenchRun;
}) {
  const [downloadFeedback, setDownloadFeedback] = useState<{
    state: "idle" | "downloaded" | "failed";
    message: string;
  }>({ state: "idle", message: "" });
  const lastDownloadMessageRef = useRef("");
  const resetKey = `${protocol.id}:${run.seed}:${run.log.length}`;

  useEffect(() => {
    setDownloadFeedback({ state: "idle", message: "" });
    lastDownloadMessageRef.current = "";
  }, [resetKey]);

  const debrief = run.debrief;
  if (!debrief) return null;
  const label = (met: boolean | null) =>
    met === null ? "Not applicable" : met ? "Met" : "Missed";
  function handleDownloadJson() {
    const payload = buildDebriefJsonPayload(protocol, run);
    const ok = downloadTextFile(
      `${protocol.id}-seed-${run.seed}-debrief.json`,
      JSON.stringify(payload, null, 2),
      "application/json;charset=utf-8",
      "Bench debrief JSON download failed",
    );
    let nextMessage = ok ? "Downloaded debrief JSON." : "Download failed";
    if (nextMessage === lastDownloadMessageRef.current) {
      nextMessage += "\u00A0";
    }
    lastDownloadMessageRef.current = nextMessage;
    setDownloadFeedback({
      state: ok ? "downloaded" : "failed",
      message: nextMessage,
    });
  }
  return (
    <section className="card bench-debrief" aria-labelledby="debrief-title">
      <h3 id="debrief-title">Debrief</h3>
      <p>
        {debrief.met_count} of {debrief.applicable_count} applicable checkpoints
        met. Missed: {debrief.missed.critical} critical, {debrief.missed.major}{" "}
        major, {debrief.missed.minor} minor.{" "}
        {debrief.all_critical_met
          ? "Every critical checkpoint was met."
          : "At least one critical checkpoint was missed."}
      </p>
      <div className="bench-debrief-actions">
        <CopyTextButton
          label="Copy debrief (Markdown)"
          copiedMessage="Copied debrief"
          resetKey={resetKey}
          getText={() => buildDebriefMarkdown(protocol, run)}
        />
        <span className="copy-control">
          <button
            type="button"
            className="copy-button"
            onClick={handleDownloadJson}
            data-downloaded={
              downloadFeedback.state === "downloaded" ? "" : undefined
            }
            data-failed={downloadFeedback.state === "failed" ? "" : undefined}
          >
            Download debrief (.json)
          </button>
          <span
            className="copy-status"
            aria-live="polite"
            aria-atomic="true"
            data-state={downloadFeedback.state}
          >
            {downloadFeedback.message}
          </span>
        </span>
      </div>
      {debrief.revealed.length > 0 && (
        <>
          <h4>What you could not see</h4>
          <ul>
            {debrief.revealed.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        </>
      )}
      <div
        className="table-scroll"
        role="region"
        aria-label="Debrief checkpoints"
        tabIndex={0}
      >
        <table className="bench-checkpoints">
          <thead>
            <tr>
              <th scope="col">Checkpoint</th>
              <th scope="col">Severity</th>
              <th scope="col">Result</th>
            </tr>
          </thead>
          <tbody>
            {debrief.checkpoints.map((row) => (
              <tr key={row.id} className={`bench-met-${String(row.met)}`}>
                <td>
                  <strong>{row.description}</strong>
                  <br />
                  {row.detail}
                  <br />
                  <span className="muted">
                    Why: {row.rationale}
                    {row.source.kind === "cited"
                      ? ` Source: ${row.source.source_id}, ${row.source.location}.`
                      : " Source: a typical value or model chosen for this simulation."}
                  </span>
                </td>
                <td>{row.severity}</td>
                <td>{label(row.met)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <p className="muted">{debrief.note}</p>
    </section>
  );
}
