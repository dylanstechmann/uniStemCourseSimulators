import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { afterEach, describe, expect, it, vi } from "vitest";
import {
  applyThemeMeta,
  COLOR_SCHEME_PREF_KEY,
  computeComfortToggleTarget,
  getSystemTheme,
  readThemePreference,
  resolveTheme,
  subscribeThemeChanges,
  writeThemePreference,
} from "./theme";

afterEach(() => {
  vi.restoreAllMocks();
  try {
    window.localStorage.clear();
  } catch {
    // Ignore storage cleanup errors when Storage is mocked.
  }
  document.querySelector('meta[name="color-scheme"]')?.remove();
});

describe("theme preference storage and meta synchronization", () => {
  it("persists only explicit light or dark overrides and removes the key for system", () => {
    expect(readThemePreference()).toBe("system");

    writeThemePreference("dark");
    expect(window.localStorage.getItem(COLOR_SCHEME_PREF_KEY)).toBe("dark");
    expect(readThemePreference()).toBe("dark");

    writeThemePreference("light");
    expect(window.localStorage.getItem(COLOR_SCHEME_PREF_KEY)).toBe("light");
    expect(readThemePreference()).toBe("light");

    writeThemePreference("system");
    expect(window.localStorage.getItem(COLOR_SCHEME_PREF_KEY)).toBeNull();
    expect(readThemePreference()).toBe("system");
  });

  it("ignores unrecognized stored values and survives blocked storage", () => {
    window.localStorage.setItem(COLOR_SCHEME_PREF_KEY, "sepia");
    expect(readThemePreference()).toBe("system");

    vi.spyOn(Storage.prototype, "getItem").mockImplementation(() => {
      throw new DOMException("Blocked", "SecurityError");
    });
    vi.spyOn(Storage.prototype, "setItem").mockImplementation(() => {
      throw new DOMException("Blocked", "SecurityError");
    });
    vi.spyOn(Storage.prototype, "removeItem").mockImplementation(() => {
      throw new DOMException("Blocked", "SecurityError");
    });

    expect(readThemePreference()).toBe("system");
    expect(() => writeThemePreference("dark")).not.toThrow();
    expect(() => writeThemePreference("system")).not.toThrow();
  });

  it("syncs meta[name='color-scheme'] to light dark, light, or dark", () => {
    applyThemeMeta("system");
    const meta = document.querySelector('meta[name="color-scheme"]');
    expect(meta).not.toBeNull();
    expect(meta).toHaveAttribute("content", "light dark");

    applyThemeMeta("dark");
    expect(meta).toHaveAttribute("content", "dark");

    applyThemeMeta("light");
    expect(meta).toHaveAttribute("content", "light");

    applyThemeMeta("system");
    expect(meta).toHaveAttribute("content", "light dark");
  });

  it("applies stored scheme via public/theme-init.js without inline scripts", () => {
    const indexHtml = readFileSync(
      resolve(process.cwd(), "index.html"),
      "utf8",
    );
    expect(indexHtml).toMatch(
      /<meta name="color-scheme" content="light dark" \/>\s*<script src="\/theme-init\.js"><\/script>/,
    );
    // Ensure CSP-safe index.html contains no inline script tags.
    expect(indexHtml).not.toMatch(/<script(?![^>]*\bsrc=)[^>]*>/i);

    const scriptSource = readFileSync(
      resolve(process.cwd(), "public/theme-init.js"),
      "utf8",
    );
    const meta = document.createElement("meta");
    meta.setAttribute("name", "color-scheme");
    meta.setAttribute("content", "light dark");
    document.head.appendChild(meta);

    // Unset leaves light dark intact.
    new Function(scriptSource)();
    expect(meta.getAttribute("content")).toBe("light dark");

    // Stored "dark" updates meta synchronously.
    window.localStorage.setItem(COLOR_SCHEME_PREF_KEY, "dark");
    new Function(scriptSource)();
    expect(meta.getAttribute("content")).toBe("dark");

    // Stored invalid value leaves meta unchanged.
    meta.setAttribute("content", "light dark");
    window.localStorage.setItem(COLOR_SCHEME_PREF_KEY, "invalid");
    new Function(scriptSource)();
    expect(meta.getAttribute("content")).toBe("light dark");
  });
});

describe("two-state comfort toggle semantics", () => {
  it("stores literal override when opposing OS and reverts to system when matching OS", () => {
    // Starting with OS = light, preference = system -> renders light
    expect(resolveTheme("system", "light")).toBe("light");
    expect(computeComfortToggleTarget("system", "light")).toBe("dark");

    // Pinned dark while OS = light -> toggling returns to system (removes stored override)
    expect(computeComfortToggleTarget("dark", "light")).toBe("system");

    // Pinned dark when OS later switches to dark -> toggling targets light (differs from OS dark)
    expect(computeComfortToggleTarget("dark", "dark")).toBe("light");

    // Starting with OS = dark, preference = system -> renders dark -> toggle stores light
    expect(resolveTheme("system", "dark")).toBe("dark");
    expect(computeComfortToggleTarget("system", "dark")).toBe("light");

    // Pinned light while OS = dark -> toggle reverts to system
    expect(computeComfortToggleTarget("light", "dark")).toBe("system");
  });
});

describe("cross-tab storage and OS prefers-color-scheme subscriptions", () => {
  it("syncs across tabs on storage event and keeps stored overrides when OS preference changes", () => {
    const listeners = new Set<(event: MediaQueryListEvent) => void>();
    const matchMediaMock = vi.fn().mockReturnValue({
      matches: false,
      media: "(prefers-color-scheme: dark)",
      addEventListener: (
        _type: string,
        cb: (event: MediaQueryListEvent) => void,
      ) => listeners.add(cb),
      removeEventListener: (
        _type: string,
        cb: (event: MediaQueryListEvent) => void,
      ) => listeners.delete(cb),
    });
    vi.stubGlobal("matchMedia", matchMediaMock);
    expect(getSystemTheme()).toBe("light");

    writeThemePreference("dark");
    applyThemeMeta("dark");

    const onPreferenceChange = vi.fn();
    const onSystemThemeChange = vi.fn();
    const unsubscribe = subscribeThemeChanges({
      onPreferenceChange,
      onSystemThemeChange,
    });

    // OS changes to dark while user has pinned "dark": MUST NOT remove stored value!
    for (const listener of listeners) {
      listener({ matches: true } as MediaQueryListEvent);
    }
    expect(onSystemThemeChange).toHaveBeenCalledWith("dark");
    expect(window.localStorage.getItem(COLOR_SCHEME_PREF_KEY)).toBe("dark");
    expect(onPreferenceChange).not.toHaveBeenCalled();

    // Another tab changes storage to "light"
    window.dispatchEvent(
      new StorageEvent("storage", {
        key: COLOR_SCHEME_PREF_KEY,
        newValue: "light",
      }),
    );
    expect(onPreferenceChange).toHaveBeenCalledWith("light");
    expect(
      document
        .querySelector('meta[name="color-scheme"]')
        ?.getAttribute("content"),
    ).toBe("light");

    // Another tab removes storage key (returns to system)
    window.dispatchEvent(
      new StorageEvent("storage", {
        key: COLOR_SCHEME_PREF_KEY,
        newValue: null,
      }),
    );
    expect(onPreferenceChange).toHaveBeenLastCalledWith("system");
    expect(
      document
        .querySelector('meta[name="color-scheme"]')
        ?.getAttribute("content"),
    ).toBe("light dark");

    unsubscribe();
    expect(listeners.size).toBe(0);
  });
});
