try {
  const stored = window.localStorage.getItem("unistem:pref:color-scheme");
  if (stored === "light" || stored === "dark") {
    const meta = document.querySelector('meta[name="color-scheme"]');
    if (meta) {
      meta.setAttribute("content", stored);
    }
  }
} catch {
  // Storage may be unavailable or restricted; keep system color-scheme default.
}
