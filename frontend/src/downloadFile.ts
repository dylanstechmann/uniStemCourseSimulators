export function downloadTextFile(
  filename: string,
  content: string,
  mimeType: string,
  warningContext?: string,
): boolean {
  if (
    typeof document === "undefined" ||
    typeof Blob === "undefined" ||
    typeof URL === "undefined" ||
    typeof URL.createObjectURL !== "function"
  ) {
    return false;
  }

  let link: HTMLAnchorElement | null = null;
  let objectUrl = "";
  let succeeded = false;
  try {
    const blob = new Blob([content], { type: mimeType });
    objectUrl = URL.createObjectURL(blob);
    link = document.createElement("a");
    link.href = objectUrl;
    link.download = filename;
    document.body.append(link);
    link.click();
    succeeded = true;
    return true;
  } catch (error) {
    console.warn(
      warningContext
        ? `${warningContext} (${filename})`
        : `File download failed for ${filename}`,
      error instanceof Error ? error.name : "error",
    );
    if (objectUrl && typeof URL.revokeObjectURL === "function") {
      try {
        URL.revokeObjectURL(objectUrl);
      } catch {
        // Ignore teardown error from synthetic URL implementations.
      }
    }
    return false;
  } finally {
    link?.remove();
    if (succeeded && objectUrl && typeof URL.revokeObjectURL === "function") {
      const urlToRevoke = objectUrl;
      const revoke = () => {
        try {
          URL.revokeObjectURL(urlToRevoke);
        } catch {
          // Ignore teardown error from synthetic URL implementations.
        }
      };
      if (typeof setTimeout === "function") {
        setTimeout(revoke, 10_000);
      } else {
        revoke();
      }
    }
  }
}
