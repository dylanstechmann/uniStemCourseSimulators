export const COLOR_SCHEME_PREF_KEY = "unistem:pref:color-scheme";

export type ThemePreference = "system" | "light" | "dark";
export type ResolvedTheme = "light" | "dark";

const DARK_MEDIA_QUERY = "(prefers-color-scheme: dark)";

export function parseThemePreference(
  value: string | null | undefined,
): ThemePreference {
  if (value === "light" || value === "dark") return value;
  return "system";
}

export function readThemePreference(): ThemePreference {
  try {
    return parseThemePreference(
      window.localStorage.getItem(COLOR_SCHEME_PREF_KEY),
    );
  } catch {
    return "system";
  }
}

export function writeThemePreference(preference: ThemePreference): void {
  try {
    if (preference === "light" || preference === "dark") {
      window.localStorage.setItem(COLOR_SCHEME_PREF_KEY, preference);
    } else {
      window.localStorage.removeItem(COLOR_SCHEME_PREF_KEY);
    }
  } catch {
    // Storage may be unavailable or restricted; keep in-memory state only.
  }
}

export function getSystemTheme(): ResolvedTheme {
  if (
    typeof window !== "undefined" &&
    typeof window.matchMedia === "function"
  ) {
    return window.matchMedia(DARK_MEDIA_QUERY).matches ? "dark" : "light";
  }
  return "light";
}

export function resolveTheme(
  preference: ThemePreference,
  systemTheme: ResolvedTheme,
): ResolvedTheme {
  return preference === "system" ? systemTheme : preference;
}

export function themeMetaContent(preference: ThemePreference): string {
  return preference === "system" ? "light dark" : preference;
}

export function applyThemeMeta(preference: ThemePreference): void {
  if (typeof document === "undefined") return;
  let meta = document.querySelector<HTMLMetaElement>(
    'meta[name="color-scheme"]',
  );
  if (!meta) {
    meta = document.createElement("meta");
    meta.setAttribute("name", "color-scheme");
    document.head.appendChild(meta);
  }
  meta.setAttribute("content", themeMetaContent(preference));
}

/**
 * Two-state comfort toggle per Modern Web Guidance:
 * - Target is the opposite of the currently rendered scheme.
 * - If the target matches the current system preference, return "system" so
 *   the stored override is removed rather than invisibly pinned.
 * - Otherwise store the literal "light" or "dark" override.
 */
export function computeComfortToggleTarget(
  preference: ThemePreference,
  systemTheme: ResolvedTheme,
): ThemePreference {
  const rendered = resolveTheme(preference, systemTheme);
  const target: ResolvedTheme = rendered === "dark" ? "light" : "dark";
  return target === systemTheme ? "system" : target;
}

export function subscribeThemeChanges({
  onPreferenceChange,
  onSystemThemeChange,
}: {
  onPreferenceChange: (preference: ThemePreference) => void;
  onSystemThemeChange: (systemTheme: ResolvedTheme) => void;
}): () => void {
  if (typeof window === "undefined") {
    return () => {};
  }

  const handleStorage = (event: StorageEvent) => {
    if (event.key !== COLOR_SCHEME_PREF_KEY && event.key !== null) return;
    const next =
      event.key === COLOR_SCHEME_PREF_KEY
        ? parseThemePreference(event.newValue)
        : readThemePreference();
    applyThemeMeta(next);
    onPreferenceChange(next);
  };
  window.addEventListener("storage", handleStorage);

  let removeMediaListener: (() => void) | null = null;
  if (typeof window.matchMedia === "function") {
    const mediaQuery = window.matchMedia(DARK_MEDIA_QUERY);
    const handleMediaChange = (event: MediaQueryListEvent) => {
      // Update resolved display label only; never retroactively remove a stored override.
      onSystemThemeChange(event.matches ? "dark" : "light");
    };
    if (typeof mediaQuery.addEventListener === "function") {
      mediaQuery.addEventListener("change", handleMediaChange);
      removeMediaListener = () =>
        mediaQuery.removeEventListener("change", handleMediaChange);
    } else if (typeof mediaQuery.addListener === "function") {
      mediaQuery.addListener(handleMediaChange);
      removeMediaListener = () => mediaQuery.removeListener(handleMediaChange);
    }
  }

  return () => {
    window.removeEventListener("storage", handleStorage);
    removeMediaListener?.();
  };
}
