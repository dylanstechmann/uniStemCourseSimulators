import {
  useEffect,
  useId,
  useMemo,
  useRef,
  useState,
  type RefObject,
} from "react";
import { benchCatalog, benchCategories } from "../benchCatalog";
import { studyToolCatalog } from "../studyToolCatalog";
import type { CourseSummary, DegreeTrack } from "../types";

type QuickJumpKind =
  "Degree track" | "Course" | "Study tool" | "Bench practice";

type QuickJumpItem = {
  key: string;
  kind: QuickJumpKind;
  title: string;
  subtitle: string;
  href: string;
  titleLower: string;
  haystack: string;
};

const MAX_INITIAL_PER_KIND = 4;
const MAX_FILTERED_RESULTS = 24;

export function openQuickJumpDialog(dialog: HTMLDialogElement | null): void {
  if (!dialog || dialog.open) return;
  if (typeof dialog.showModal === "function") {
    dialog.showModal();
  } else {
    dialog.setAttribute("open", "");
    dialog.querySelector<HTMLElement>("[autofocus]")?.focus();
  }
}

export function closeQuickJumpDialog(dialog: HTMLDialogElement | null): void {
  if (!dialog) return;
  if (typeof dialog.close === "function") {
    if (dialog.open) dialog.close();
  } else {
    dialog.removeAttribute("open");
    dialog.dispatchEvent(new Event("close"));
  }
}

export function QuickJumpDialog({
  courses,
  degreeTracks = [],
  dialogRef,
}: {
  courses: CourseSummary[];
  degreeTracks?: DegreeTrack[];
  dialogRef: RefObject<HTMLDialogElement | null>;
}) {
  const [query, setQuery] = useState("");
  const inputRef = useRef<HTMLInputElement>(null);
  const titleId = useId();
  const searchInputId = useId();

  useEffect(() => {
    inputRef.current?.setAttribute("autofocus", "");
  }, []);

  useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog) return;
    const handleClose = () => {
      dialog.returnValue = "";
      setQuery("");
    };
    dialog.addEventListener("close", handleClose);
    return () => dialog.removeEventListener("close", handleClose);
  }, [dialogRef]);

  useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog) return;
    if (
      typeof HTMLDialogElement !== "undefined" &&
      "closedBy" in HTMLDialogElement.prototype
    ) {
      return;
    }
    const isOutside = (event: PointerEvent) => {
      const rect = dialog.getBoundingClientRect();
      return (
        event.clientX < rect.left ||
        event.clientX > rect.right ||
        event.clientY < rect.top ||
        event.clientY > rect.bottom
      );
    };
    let pressedOutside = false;
    const handlePointerDown = (event: PointerEvent) => {
      if (!dialog.open) return;
      pressedOutside = isOutside(event);
    };
    const handlePointerUp = (event: PointerEvent) => {
      if (dialog.open && pressedOutside && isOutside(event)) {
        closeQuickJumpDialog(dialog);
      }
      pressedOutside = false;
    };
    dialog.addEventListener("pointerdown", handlePointerDown);
    dialog.addEventListener("pointerup", handlePointerUp);
    return () => {
      dialog.removeEventListener("pointerdown", handlePointerDown);
      dialog.removeEventListener("pointerup", handlePointerUp);
    };
  }, [dialogRef]);

  useEffect(() => {
    const handleKeyDown = (event: KeyboardEvent) => {
      if (
        (event.ctrlKey || event.metaKey) &&
        !event.altKey &&
        event.key.toLowerCase() === "k"
      ) {
        const dialog = dialogRef.current;
        if (!dialog || dialog.open) return;
        event.preventDefault();
        openQuickJumpDialog(dialog);
      }
    };
    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [dialogRef]);

  const allItems = useMemo<QuickJumpItem[]>(() => {
    const benchLabelByCategory = new Map(
      benchCategories.map((category) => [category.id, category.label]),
    );
    const trackItems: QuickJumpItem[] = degreeTracks.map((track) => {
      const courseIds = new Set([
        ...track.foundation_course_ids,
        ...track.core_course_ids,
        ...track.advanced_or_queued_course_ids,
      ]);
      return {
        key: `track:${track.id}`,
        kind: "Degree track",
        title: track.title,
        subtitle: `${courseIds.size} courses · ${track.hands_on_projects.length} hands-on builds`,
        href: `#/courses?track=${encodeURIComponent(track.id)}`,
        titleLower: track.title.toLowerCase(),
        haystack: [
          track.title,
          track.goal,
          track.id,
          "degree track",
          ...track.hands_on_projects.map((project) => project.title),
        ]
          .join(" ")
          .toLowerCase(),
      };
    });
    const courseItems: QuickJumpItem[] = courses.map((course) => ({
      key: `course:${course.id}`,
      kind: "Course",
      title: course.title,
      subtitle: `${course.domain} · ${course.level} · ${course.lesson_count} lessons`,
      href: `#/course/${encodeURIComponent(course.id)}`,
      titleLower: course.title.toLowerCase(),
      haystack: [
        course.title,
        course.domain,
        course.level,
        course.description,
        course.id,
      ]
        .join(" ")
        .toLowerCase(),
    }));
    const toolItems: QuickJumpItem[] = studyToolCatalog.map((tool) => ({
      key: `tool:${tool.id}`,
      kind: "Study tool",
      title: tool.title,
      subtitle: tool.description,
      href: `#/tools/${encodeURIComponent(tool.id)}`,
      titleLower: tool.title.toLowerCase(),
      haystack: [tool.title, tool.description, tool.id, tool.category]
        .join(" ")
        .toLowerCase(),
    }));
    const benchItems: QuickJumpItem[] = benchCatalog.map((protocol) => {
      const categoryLabel =
        benchLabelByCategory.get(protocol.category) ?? protocol.category;
      return {
        key: `bench:${protocol.id}`,
        kind: "Bench practice",
        title: protocol.title,
        subtitle: categoryLabel,
        href: `#/bench/${encodeURIComponent(protocol.id)}`,
        titleLower: protocol.title.toLowerCase(),
        haystack: [protocol.title, protocol.id, categoryLabel]
          .join(" ")
          .toLowerCase(),
      };
    });
    return [...trackItems, ...courseItems, ...toolItems, ...benchItems];
  }, [courses, degreeTracks]);

  const normalizedQuery = query.trim().toLowerCase();

  const { visibleItems, totalMatches } = useMemo(() => {
    if (!normalizedQuery) {
      const counts: Record<QuickJumpKind, number> = {
        "Degree track": 0,
        Course: 0,
        "Study tool": 0,
        "Bench practice": 0,
      };
      const initial: QuickJumpItem[] = [];
      for (const item of allItems) {
        if (counts[item.kind] < MAX_INITIAL_PER_KIND) {
          counts[item.kind] += 1;
          initial.push(item);
        }
      }
      return { visibleItems: initial, totalMatches: allItems.length };
    }

    const matched = allItems.filter((item) =>
      item.haystack.includes(normalizedQuery),
    );
    matched.sort((a, b) => {
      const aStarts = a.titleLower.startsWith(normalizedQuery) ? 0 : 1;
      const bStarts = b.titleLower.startsWith(normalizedQuery) ? 0 : 1;
      if (aStarts !== bStarts) return aStarts - bStarts;
      const aTitleHit = a.titleLower.includes(normalizedQuery) ? 0 : 1;
      const bTitleHit = b.titleLower.includes(normalizedQuery) ? 0 : 1;
      if (aTitleHit !== bTitleHit) return aTitleHit - bTitleHit;
      return a.title.localeCompare(b.title);
    });
    return {
      visibleItems: matched.slice(0, MAX_FILTERED_RESULTS),
      totalMatches: matched.length,
    };
  }, [allItems, normalizedQuery]);

  const dialogAttrs = { closedby: "any" } as Record<string, string>;

  return (
    <dialog
      ref={dialogRef}
      className="quick-jump-dialog"
      aria-labelledby={titleId}
      {...dialogAttrs}
    >
      <div className="quick-jump-header">
        <div>
          <h2 id={titleId}>Quick jump</h2>
          <p className="muted quick-jump-scope">
            {degreeTracks.length > 0
              ? `Search across ${degreeTracks.length} degree tracks, ${courses.length} courses, ${studyToolCatalog.length} study tools, and ${benchCatalog.length} bench simulations.`
              : `Search across ${courses.length} courses, ${studyToolCatalog.length} study tools, and ${benchCatalog.length} bench simulations.`}
          </p>
        </div>
        <button
          type="button"
          className="quick-jump-close"
          onClick={() => closeQuickJumpDialog(dialogRef.current)}
        >
          Close
        </button>
      </div>
      <div className="quick-jump-search">
        <label htmlFor={searchInputId}>
          Jump to course, tool, or bench lab
        </label>
        <input
          ref={inputRef}
          id={searchInputId}
          type="text"
          role="searchbox"
          inputMode="search"
          enterKeyHint="search"
          value={query}
          onChange={(event) => setQuery(event.target.value)}
          placeholder="Type a degree track, course, calculator, or bench simulation…"
          autoComplete="off"
        />
      </div>
      <p className="muted quick-jump-count" aria-live="polite">
        {normalizedQuery
          ? `${totalMatches} matching ${totalMatches === 1 ? "item" : "items"}${
              totalMatches > visibleItems.length
                ? ` (showing first ${visibleItems.length})`
                : ""
            }`
          : `Showing ${visibleItems.length} quick picks out of ${totalMatches} total items`}
      </p>
      {visibleItems.length > 0 ? (
        <ul className="quick-jump-results">
          {visibleItems.map((item) => (
            <li key={item.key}>
              <a
                className="quick-jump-result"
                href={item.href}
                onClick={() => closeQuickJumpDialog(dialogRef.current)}
              >
                <span className="quick-jump-result-head">
                  <span className="quick-jump-result-title">{item.title}</span>
                  <span className="tag quick-jump-kind">{item.kind}</span>
                </span>
                <span className="quick-jump-result-sub">{item.subtitle}</span>
              </a>
            </li>
          ))}
        </ul>
      ) : (
        <p className="empty quick-jump-empty">
          No degree tracks, courses, study tools, or bench simulations match “
          {query.trim()}”.
        </p>
      )}
    </dialog>
  );
}
