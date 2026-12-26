import type { CourseSummary } from "./types";

export function stripFilterQueryParams(query?: string): string {
  if (!query) return "";
  const params = new URLSearchParams(query);
  params.delete("course");
  params.delete("track");
  return params.toString();
}

export function removeHashQueryParam(
  paramName: "course" | "track",
  basePath: string,
  activeId?: string,
): void {
  const hash = window.location.hash;
  if (!hash) return;
  const raw = hash.startsWith("#") ? hash.slice(1) : hash;
  const qIdx = raw.indexOf("?");
  if (qIdx === -1) return;
  const pathPart = raw.slice(0, qIdx);
  const params = new URLSearchParams(raw.slice(qIdx + 1));
  if (!params.has(paramName)) return;
  params.delete(paramName);
  const segments = pathPart.split("/").filter(Boolean);
  const nextPath =
    segments.length >= 2
      ? pathPart
      : activeId
        ? `${basePath}/${encodeURIComponent(activeId)}`
        : basePath;
  const nextQuery = params.toString();
  window.location.hash = nextQuery ? `${nextPath}?${nextQuery}` : nextPath;
}

export function resolveValidCourseFilter(
  rawCourseFilter: string | null | undefined,
  courses: CourseSummary[],
  hasLinkedItems: (courseId: string) => boolean,
): string | null {
  const trimmed = rawCourseFilter?.trim();
  if (!trimmed) return null;
  const isKnown =
    courses.some((course) => course.id === trimmed) || hasLinkedItems(trimmed);
  return isKnown ? trimmed : null;
}
