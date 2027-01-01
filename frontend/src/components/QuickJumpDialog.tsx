import {
  useEffect,
  useId,
  useMemo,
  useRef,
  useState,
  type KeyboardEvent as ReactKeyboardEvent,
  type RefObject,
} from "react";
import { benchCatalog, benchCategories } from "../benchCatalog";
import { getTrackCourseIds } from "../curriculumGraph";
import { studyToolCatalog } from "../studyToolCatalog";
import type { CourseSummary, DegreeTrack } from "../types";

type QuickJumpKind =
  "Workspace" | "Degree track" | "Course" | "Study tool" | "Bench practice";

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

const WORKSPACE_SHORTCUTS: QuickJumpItem[] = [
  {
    key: "workspace:learning",
    kind: "Workspace",
    title: "My learning",
    subtitle: "Enrolled courses, reading progress, and degree track progress",
    href: "#/learning",
    titleLower: "my learning",
    haystack:
      "my learning dashboard enrolled progress due cards bookmarks workspace",
  },
  {
    key: "workspace:review",
    kind: "Workspace",
    title: "Daily review",
    subtitle: "Cross-course spaced retrieval cards across your enrollments",
    href: "#/review",
    titleLower: "daily review",
    haystack:
      "daily review cards flashcards spaced retrieval queue cross-course workspace",
  },
  {
    key: "workspace:notes",
    kind: "Workspace",
    title: "My notes",
    subtitle: "Search and review your saved lesson notes",
    href: "#/notebook",
    titleLower: "my notes",
    haystack: "my notes notebook saved lesson notes export workspace",
  },
  {
    key: "workspace:tools",
    kind: "Workspace",
    title: "Study tools",
    subtitle: "Interactive scientific calculators and curve plots",
    href: "#/tools",
    titleLower: "study tools",
    haystack: "study tools calculators equations simulators workspace",
  },
  {
    key: "workspace:bench",
    kind: "Workspace",
    title: "Bench practice",
    subtitle: "Formative lab procedure simulations and debriefs",
    href: "#/bench",
    titleLower: "bench practice",
    haystack: "bench practice labs protocols simulations debrief workspace",
  },
  {
    key: "workspace:account",
    kind: "Workspace",
    title: "Account",
    subtitle: "Session controls, display preferences, export, and deletion",
    href: "#/account",
    titleLower: "account",
    haystack:
      "account and data guest sign in register theme dark mode export delete workspace",
  },
  {
    key: "workspace:catalog",
    kind: "Workspace",
    title: "Catalog",
    subtitle: "Browse all courses, degree tracks, and curriculum pathways",
    href: "#/courses",
    titleLower: "catalog",
    haystack: "catalog course catalog home degree tracks pathways workspace",
  },
];

const fallbackInvokers = new WeakMap<HTMLDialogElement, HTMLElement | null>();

export function openQuickJumpDialog(dialog: HTMLDialogElement | null): void {
  if (!dialog || dialog.open) return;
  const list = dialog.querySelector<HTMLElement>(".quick-jump-results");
  if (list) list.scrollTop = 0;
  if (typeof dialog.showModal === "function") {
    dialog.showModal();
  } else {
    fallbackInvokers.set(
      dialog,
      document.activeElement instanceof HTMLElement
        ? document.activeElement
        : null,
    );
    dialog.setAttribute("open", "");
    dialog.querySelector<HTMLElement>("[autofocus]")?.focus();
  }
  if (list) list.scrollTop = 0;
}

export function closeQuickJumpDialog(dialog: HTMLDialogElement | null): void {
  if (!dialog) return;
  if (typeof dialog.close === "function") {
    if (dialog.open) dialog.close();
  } else {
    dialog.removeAttribute("open");
    dialog.dispatchEvent(new Event("close"));
    const invoker = fallbackInvokers.get(dialog);
    fallbackInvokers.delete(dialog);
    if (invoker && invoker.isConnected) {
      invoker.focus();
    }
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
  const [activeIndex, setActiveIndex] = useState(0);
  const inputRef = useRef<HTMLInputElement>(null);
  const listRef = useRef<HTMLUListElement>(null);
  const optionRefs = useRef<(HTMLAnchorElement | null)[]>([]);
  const titleId = useId();
  const searchInputId = useId();
  const hintId = useId();
  const listboxId = useId();
  const optionIdPrefix = useId();

  useEffect(() => {
    inputRef.current?.setAttribute("autofocus", "");
  }, []);

  useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog) return;
    const handleClose = () => {
      dialog.returnValue = "";
      setQuery("");
      setActiveIndex(0);
      if (listRef.current) {
        listRef.current.scrollTop = 0;
      }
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
      const courseIds = getTrackCourseIds(track);
      return {
        key: `track:${track.id}`,
        kind: "Degree track",
        title: track.title,
        subtitle: `${courseIds.length} courses · ${track.hands_on_projects.length} hands-on builds`,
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
    return [
      ...WORKSPACE_SHORTCUTS,
      ...trackItems,
      ...courseItems,
      ...toolItems,
      ...benchItems,
    ];
  }, [courses, degreeTracks]);

  const normalizedQuery = query.trim().toLowerCase();

  const { visibleItems, totalMatches } = useMemo(() => {
    if (!normalizedQuery) {
      const counts: Record<QuickJumpKind, number> = {
        Workspace: 0,
        "Degree track": 0,
        Course: 0,
        "Study tool": 0,
        "Bench practice": 0,
      };
      const initial: QuickJumpItem[] = [];
      for (const item of allItems) {
        const limit =
          item.kind === "Workspace"
            ? WORKSPACE_SHORTCUTS.length
            : MAX_INITIAL_PER_KIND;
        if (counts[item.kind] < limit) {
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

  const effectiveActiveIndex =
    visibleItems.length > 0
      ? Math.min(Math.max(activeIndex, 0), visibleItems.length - 1)
      : -1;
  const activeOptionId =
    effectiveActiveIndex >= 0
      ? `${optionIdPrefix}-opt-${effectiveActiveIndex}`
      : undefined;

  useEffect(() => {
    if (!dialogRef.current?.open || effectiveActiveIndex < 0) return;
    optionRefs.current[effectiveActiveIndex]?.scrollIntoView?.({
      block: "nearest",
    });
  }, [dialogRef, effectiveActiveIndex]);

  function handleInputKeyDown(event: ReactKeyboardEvent<HTMLInputElement>) {
    if (event.nativeEvent.isComposing) return;
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) {
      return;
    }
    if (visibleItems.length === 0) return;

    if (event.key === "ArrowDown") {
      event.preventDefault();
      setActiveIndex((prev) => (prev + 1) % visibleItems.length);
    } else if (event.key === "ArrowUp") {
      event.preventDefault();
      setActiveIndex(
        (prev) => (prev - 1 + visibleItems.length) % visibleItems.length,
      );
    } else if (event.key === "Enter") {
      event.preventDefault();
      const activeEl = optionRefs.current[effectiveActiveIndex];
      if (activeEl) {
        activeEl.click();
      } else {
        const selected = visibleItems[effectiveActiveIndex];
        if (selected) {
          closeQuickJumpDialog(dialogRef.current);
          window.location.hash = selected.href.startsWith("#")
            ? selected.href.slice(1)
            : selected.href;
        }
      }
    }
  }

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
          role="combobox"
          aria-expanded={visibleItems.length > 0}
          aria-controls={listboxId}
          aria-activedescendant={activeOptionId}
          aria-autocomplete="list"
          aria-describedby={hintId}
          inputMode="search"
          enterKeyHint="go"
          value={query}
          onChange={(event) => {
            setQuery(event.target.value);
            setActiveIndex(0);
          }}
          onKeyDown={handleInputKeyDown}
          placeholder="Type a workspace page, degree track, course, calculator, or bench simulation…"
          autoComplete="off"
        />
        <p id={hintId} className="muted quick-jump-hint">
          Use ↑/↓ to select, Enter to open, Esc to close
        </p>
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
      <ul
        ref={listRef}
        id={listboxId}
        role="listbox"
        aria-label="Quick jump results"
        className="quick-jump-results"
        hidden={visibleItems.length === 0}
      >
        {visibleItems.map((item, index) => {
          const isActive = index === effectiveActiveIndex;
          return (
            <li key={item.key} role="none">
              <a
                ref={(el) => {
                  optionRefs.current[index] = el;
                }}
                id={`${optionIdPrefix}-opt-${index}`}
                role="option"
                aria-selected={isActive}
                tabIndex={-1}
                className={`quick-jump-result${isActive ? " is-active" : ""}`}
                href={item.href}
                onMouseEnter={() => setActiveIndex(index)}
                onClick={() => closeQuickJumpDialog(dialogRef.current)}
              >
                <span className="quick-jump-result-head">
                  <span className="quick-jump-result-title">{item.title}</span>
                  <span className="tag quick-jump-kind">{item.kind}</span>
                </span>
                <span className="quick-jump-result-sub">{item.subtitle}</span>
              </a>
            </li>
          );
        })}
      </ul>
      {visibleItems.length === 0 && (
        <p className="empty quick-jump-empty">
          No workspace pages, degree tracks, courses, study tools, or bench
          simulations match “{query.trim()}”.
        </p>
      )}
    </dialog>
  );
}
