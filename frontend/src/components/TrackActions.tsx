import { useCallback, useEffect, useRef, useState } from "react";
import { benchCatalog } from "../benchCatalog";
import { studyToolCatalog } from "../studyToolCatalog";
import {
  buildTrackStudyPlanMarkdown,
  downloadTrackStudyPlanMarkdown,
} from "../trackExport";
import type { CurriculumNode, DegreeTrack } from "../types";

export type TrackActionFeedbackState =
  "idle" | "copied" | "downloaded" | "pinned" | "unpinned" | "failed";

export function useTransientStatus<TMeta = undefined>(autoClearMs = 2000) {
  const [status, setStatus] = useState<{
    meta: TMeta | undefined;
    state: TrackActionFeedbackState;
    message: string;
  }>({ meta: undefined, state: "idle", message: "" });
  const timerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const isMountedRef = useRef(true);
  const lastMessageRef = useRef("");

  useEffect(() => {
    isMountedRef.current = true;
    return () => {
      isMountedRef.current = false;
      if (timerRef.current !== null) {
        clearTimeout(timerRef.current);
        timerRef.current = null;
      }
    };
  }, []);

  const report = useCallback(
    (
      state: Exclude<TrackActionFeedbackState, "idle">,
      rawMessage: string,
      meta?: TMeta,
    ) => {
      if (!isMountedRef.current) return;
      if (timerRef.current !== null) {
        clearTimeout(timerRef.current);
        timerRef.current = null;
      }
      let message = rawMessage;
      if (message === lastMessageRef.current) {
        message += "\u00A0";
      }
      lastMessageRef.current = message;
      setStatus({ meta, state, message });
      if (state !== "failed") {
        timerRef.current = setTimeout(() => {
          timerRef.current = null;
          if (isMountedRef.current) {
            setStatus({ meta: undefined, state: "idle", message: "" });
          }
        }, autoClearMs);
      }
    },
    [autoClearMs],
  );

  return { status, report };
}

export function TrackPinButton({
  trackId,
  trackTitle,
  isPinned,
  onTogglePinTrack,
}: {
  trackId: string;
  trackTitle: string;
  isPinned: boolean;
  onTogglePinTrack: (trackId: string) => void;
}) {
  return (
    <button
      type="button"
      className="track-pin-button"
      aria-pressed={isPinned}
      onClick={() => onTogglePinTrack(trackId)}
    >
      Pin target track <span className="sr-only">for {trackTitle}</span>
    </button>
  );
}

export function CopyTrackLinkButton({
  track,
  activeState,
  onFeedback,
}: {
  track: DegreeTrack;
  activeState: TrackActionFeedbackState;
  onFeedback: (state: "copied" | "failed", message: string) => void;
}) {
  const isMountedRef = useRef(true);

  useEffect(() => {
    isMountedRef.current = true;
    return () => {
      isMountedRef.current = false;
    };
  }, []);

  async function handleCopy() {
    const trackUrl = `${window.location.origin}${window.location.pathname}#/courses?track=${encodeURIComponent(track.id)}`;
    let ok = false;
    try {
      if (typeof navigator.clipboard?.writeText === "function") {
        await navigator.clipboard.writeText(trackUrl);
        ok = true;
      }
    } catch {
      // Clipboard access denied or unavailable; fall through with ok = false.
    }
    if (!isMountedRef.current) return;
    onFeedback(
      ok ? "copied" : "failed",
      ok ? "Copied track link" : "Copy failed",
    );
  }

  return (
    <button
      type="button"
      className="copy-button"
      onClick={() => void handleCopy()}
      data-copied={activeState === "copied" ? "" : undefined}
      data-failed={activeState === "failed" ? "" : undefined}
    >
      Copy track link <span className="sr-only">for {track.title}</span>
    </button>
  );
}

export function DownloadTrackPlanButton({
  track,
  nodesById,
  enrolledCourseIds,
  activeState,
  onFeedback,
}: {
  track: DegreeTrack;
  nodesById: ReadonlyMap<string, CurriculumNode>;
  enrolledCourseIds: ReadonlySet<string>;
  activeState: TrackActionFeedbackState;
  onFeedback: (state: "downloaded" | "failed") => void;
}) {
  function handleDownload() {
    const markdown = buildTrackStudyPlanMarkdown({
      track,
      nodesById,
      enrolledCourseIds,
      studyTools: studyToolCatalog,
      benchProtocols: benchCatalog,
    });
    const ok = downloadTrackStudyPlanMarkdown(track, markdown);
    onFeedback(ok ? "downloaded" : "failed");
  }

  return (
    <button
      type="button"
      className="copy-button"
      onClick={handleDownload}
      data-downloaded={activeState === "downloaded" ? "" : undefined}
      data-failed={activeState === "failed" ? "" : undefined}
    >
      Download study plan (.md){" "}
      <span className="sr-only">for {track.title}</span>
    </button>
  );
}

export function TrackActions({
  track,
  isFilteredToTrack,
  onFilterToTrack,
  isPinned,
  onTogglePinTrack,
  nodesById,
  enrolledCourseIds,
}: {
  track: DegreeTrack;
  isFilteredToTrack: boolean;
  onFilterToTrack: (trackId: string) => void;
  isPinned: boolean;
  onTogglePinTrack?: (trackId: string) => void;
  nodesById: ReadonlyMap<string, CurriculumNode>;
  enrolledCourseIds: ReadonlySet<string>;
}) {
  const { status, report } = useTransientStatus<"copy" | "download">();

  return (
    <div className="track-actions">
      <button
        type="button"
        onClick={() => onFilterToTrack(isFilteredToTrack ? "all" : track.id)}
        aria-pressed={isFilteredToTrack}
      >
        Filter catalog to this track{" "}
        <span className="sr-only">for {track.title}</span>
      </button>
      {onTogglePinTrack && (
        <TrackPinButton
          trackId={track.id}
          trackTitle={track.title}
          isPinned={isPinned}
          onTogglePinTrack={onTogglePinTrack}
        />
      )}
      <CopyTrackLinkButton
        track={track}
        activeState={status.meta === "copy" ? status.state : "idle"}
        onFeedback={(state, message) => report(state, message, "copy")}
      />
      <DownloadTrackPlanButton
        track={track}
        nodesById={nodesById}
        enrolledCourseIds={enrolledCourseIds}
        activeState={status.meta === "download" ? status.state : "idle"}
        onFeedback={(state) =>
          report(
            state,
            state === "downloaded"
              ? "Downloaded study plan"
              : "Download failed",
            "download",
          )
        }
      />
      <span
        className="copy-status track-actions-status"
        aria-live="polite"
        aria-atomic="true"
        data-state={status.state}
      >
        {status.message}
      </span>
    </div>
  );
}
