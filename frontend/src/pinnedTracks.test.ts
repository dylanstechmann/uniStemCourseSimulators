import { afterEach, describe, expect, it, vi } from "vitest";
import {
  PINNED_TRACKS_STORAGE_KEY,
  clearPinnedTrackIds,
  parsePinnedTrackIds,
  readPinnedTrackIds,
  subscribePinnedTrackChanges,
  togglePinnedTrackId,
  writePinnedTrackIds,
} from "./pinnedTracks";

afterEach(() => {
  vi.restoreAllMocks();
  try {
    window.localStorage.clear();
  } catch {
    // Ignore storage restriction during cleanup.
  }
});

describe("pinned target tracks localStorage persistence", () => {
  it("uses the namespaced unistem:pref:pinned-tracks key and reads, writes, deduplicates, toggles, and clears", () => {
    expect(PINNED_TRACKS_STORAGE_KEY).toBe("unistem:pref:pinned-tracks");
    expect(readPinnedTrackIds()).toEqual([]);

    expect(writePinnedTrackIds(["track-a", "track-b", "track-a", "  "])).toBe(
      true,
    );
    expect(window.localStorage.getItem(PINNED_TRACKS_STORAGE_KEY)).toBe(
      JSON.stringify(["track-a", "track-b"]),
    );
    expect(readPinnedTrackIds()).toEqual(["track-a", "track-b"]);

    const initial = ["track-a"];
    const added = togglePinnedTrackId(initial, "track-b");
    expect(added).toEqual(["track-a", "track-b"]);
    expect(initial).toEqual(["track-a"]);
    expect(togglePinnedTrackId(added, "track-a")).toEqual(["track-b"]);
    expect(togglePinnedTrackId(added, "INVALID_ID!")).toEqual(added);

    expect(clearPinnedTrackIds()).toBe(true);
    expect(window.localStorage.getItem(PINNED_TRACKS_STORAGE_KEY)).toBeNull();
    expect(readPinnedTrackIds()).toEqual([]);
  });

  it("enforces 16 KiB raw payload limit, 64-entry cap, and lowercase alphanumeric-hyphen ID regex", () => {
    const oversized = JSON.stringify(
      Array.from({ length: 1200 }, (_, i) => `track-item-${i}-abcdef`),
    );
    expect(oversized.length).toBeGreaterThan(16384);
    expect(parsePinnedTrackIds(oversized)).toEqual([]);

    const eightyValid = Array.from({ length: 80 }, (_, i) => `track-${i}`);
    const parsedCap = parsePinnedTrackIds(JSON.stringify(eightyValid));
    expect(parsedCap).toHaveLength(64);
    expect(parsedCap[0]).toBe("track-0");
    expect(parsedCap[63]).toBe("track-63");

    const mixedPayload = JSON.stringify([
      "track-valid-1",
      "Track-Uppercase",
      "-leading-hyphen",
      "has spaces",
      "has/slash",
      "a".repeat(129),
      "a".repeat(128),
      123,
      null,
      "",
      " track-valid-2 ",
      "track-valid-1",
    ]);
    expect(parsePinnedTrackIds(mixedPayload)).toEqual([
      "track-valid-1",
      "a".repeat(128),
      "track-valid-2",
    ]);
  });

  it("recovers from corrupt JSON and emits concise console.warn without leaking raw payloads", () => {
    const warnSpy = vi.spyOn(console, "warn").mockImplementation(() => {});
    const secretPayload = "{secret-corrupt-payload-marker";

    expect(parsePinnedTrackIds(secretPayload)).toEqual([]);
    expect(parsePinnedTrackIds('{"id":"track-a"}')).toEqual([]);

    window.localStorage.setItem(PINNED_TRACKS_STORAGE_KEY, secretPayload);
    expect(readPinnedTrackIds()).toEqual([]);

    expect(warnSpy).toHaveBeenCalled();
    for (const call of warnSpy.mock.calls) {
      expect(call.join(" ")).not.toContain("secret-corrupt-payload-marker");
    }

    vi.spyOn(Storage.prototype, "getItem").mockImplementation(() => {
      throw new DOMException("Denied", "SecurityError");
    });
    vi.spyOn(Storage.prototype, "setItem").mockImplementation(() => {
      throw new DOMException("Denied", "SecurityError");
    });
    vi.spyOn(Storage.prototype, "removeItem").mockImplementation(() => {
      throw new DOMException("Denied", "SecurityError");
    });
    expect(readPinnedTrackIds()).toEqual([]);
    expect(writePinnedTrackIds(["track-a"])).toBe(false);
    expect(clearPinnedTrackIds()).toBe(false);
  });

  it("synchronizes pinned tracks across tabs and ignores non-localStorage storageAreas", () => {
    const onChange = vi.fn();
    const unsubscribe = subscribePinnedTrackChanges(onChange);

    // Unrelated key is ignored
    window.dispatchEvent(
      new StorageEvent("storage", {
        key: "other-key",
        newValue: '["track-z"]',
      }),
    );
    expect(onChange).not.toHaveBeenCalled();

    // Non-localStorage storageArea (e.g. sessionStorage) is ignored
    window.dispatchEvent(
      new StorageEvent("storage", {
        key: PINNED_TRACKS_STORAGE_KEY,
        newValue: '["track-session"]',
        storageArea: window.sessionStorage,
      }),
    );
    expect(onChange).not.toHaveBeenCalled();

    // Matching key with localStorage (or null storageArea in jsdom) updates subscribers
    window.dispatchEvent(
      new StorageEvent("storage", {
        key: PINNED_TRACKS_STORAGE_KEY,
        newValue: JSON.stringify(["track-a", "track-b"]),
        storageArea: window.localStorage,
      }),
    );
    expect(onChange).toHaveBeenLastCalledWith(["track-a", "track-b"]);

    // Storage clear (key: null) re-reads localStorage
    window.localStorage.clear();
    window.dispatchEvent(
      new StorageEvent("storage", {
        key: null,
        storageArea: window.localStorage,
      }),
    );
    expect(onChange).toHaveBeenLastCalledWith([]);

    unsubscribe();
  });
});
