export const PINNED_TRACKS_STORAGE_KEY = "unistem:pref:pinned-tracks";

const MAX_RAW_PINNED_BYTES = 16384;
const MAX_PINNED_TRACK_COUNT = 64;
const VALID_TRACK_ID_RE = /^[a-z0-9][a-z0-9-]{0,127}$/;

function normalizePinnedIds(values: readonly unknown[]): string[] {
  const seen = new Set<string>();
  const result: string[] = [];
  for (const value of values) {
    if (typeof value !== "string") continue;
    const trimmed = value.trim();
    if (!trimmed || !VALID_TRACK_ID_RE.test(trimmed) || seen.has(trimmed)) {
      continue;
    }
    seen.add(trimmed);
    result.push(trimmed);
    if (result.length >= MAX_PINNED_TRACK_COUNT) break;
  }
  return result;
}

export function parsePinnedTrackIds(raw: string | null | undefined): string[] {
  if (!raw || raw.length > MAX_RAW_PINNED_BYTES) return [];
  try {
    const parsed: unknown = JSON.parse(raw);
    if (!Array.isArray(parsed)) return [];
    return normalizePinnedIds(parsed);
  } catch (error) {
    console.warn(
      "Ignoring invalid pinned tracks preference in localStorage:",
      error instanceof Error ? error.name : "ParseError",
    );
    return [];
  }
}

export function readPinnedTrackIds(): string[] {
  if (typeof window === "undefined") return [];
  try {
    return parsePinnedTrackIds(
      window.localStorage.getItem(PINNED_TRACKS_STORAGE_KEY),
    );
  } catch (error) {
    console.warn(
      "Unable to read pinned tracks preference from localStorage:",
      error instanceof Error ? error.name : "StorageError",
    );
    return [];
  }
}

export function writePinnedTrackIds(ids: readonly string[]): boolean {
  if (typeof window === "undefined") return false;
  try {
    const normalized = normalizePinnedIds(ids);
    window.localStorage.setItem(
      PINNED_TRACKS_STORAGE_KEY,
      JSON.stringify(normalized),
    );
    return true;
  } catch (error) {
    console.warn(
      "Unable to persist pinned tracks preference to localStorage:",
      error instanceof Error ? error.name : "StorageError",
    );
    return false;
  }
}

export function clearPinnedTrackIds(): boolean {
  if (typeof window === "undefined") return false;
  try {
    window.localStorage.removeItem(PINNED_TRACKS_STORAGE_KEY);
    return true;
  } catch (error) {
    console.warn(
      "Unable to clear pinned tracks preference from localStorage:",
      error instanceof Error ? error.name : "StorageError",
    );
    return false;
  }
}

export function togglePinnedTrackId(
  currentIds: readonly string[],
  trackId: string,
): string[] {
  const normalized = normalizePinnedIds(currentIds);
  const trimmed = trackId.trim();
  if (!trimmed || !VALID_TRACK_ID_RE.test(trimmed)) return normalized;
  if (normalized.includes(trimmed)) {
    return normalized.filter((id) => id !== trimmed);
  }
  return normalizePinnedIds([...normalized, trimmed]);
}

export function subscribePinnedTrackChanges(
  onChange: (ids: string[]) => void,
): () => void {
  if (typeof window === "undefined") {
    return () => {};
  }
  const handleStorage = (event: StorageEvent) => {
    if (event.storageArea && event.storageArea !== window.localStorage) {
      return;
    }
    if (event.key !== PINNED_TRACKS_STORAGE_KEY && event.key !== null) return;
    const next =
      event.key === PINNED_TRACKS_STORAGE_KEY
        ? parsePinnedTrackIds(event.newValue)
        : readPinnedTrackIds();
    onChange(next);
  };
  window.addEventListener("storage", handleStorage);
  return () => {
    window.removeEventListener("storage", handleStorage);
  };
}
