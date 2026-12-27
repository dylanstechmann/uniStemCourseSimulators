import { Suspense } from "react";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";
import { retryableLazy } from "../retryableLazy";
import { ChunkErrorBoundary } from "./ChunkErrorBoundary";

afterEach(() => {
  window.location.hash = "";
  vi.restoreAllMocks();
});

describe("ChunkErrorBoundary and retryableLazy", () => {
  it("catches lazy view errors with Retry, Reload page, resetKey recovery, headingLevel, and diagnostic logging", async () => {
    const user = userEvent.setup();
    const errorSpy = vi.spyOn(console, "error").mockImplementation(() => {});
    const warnSpy = vi.spyOn(console, "warn").mockImplementation(() => {});

    let shouldThrow = true;
    function FlakyView() {
      if (shouldThrow) {
        throw new Error("Failed to fetch dynamically imported module");
      }
      return <h2>Recovered lazy view</h2>;
    }

    const onReload = vi.fn();
    const { rerender } = render(
      <ChunkErrorBoundary
        resetKey="route-a"
        label="daily review"
        onReload={onReload}
      >
        <FlakyView />
      </ChunkErrorBoundary>,
    );

    const alert = screen.getByRole("alert");
    expect(
      within(alert).getByRole("heading", {
        name: "Unable to load daily review",
        level: 2,
      }),
    ).toBeInTheDocument();
    expect(warnSpy).toHaveBeenCalledWith(
      'Unable to load view chunk "daily review"',
      "Error",
    );
    await user.click(
      within(alert).getByRole("button", { name: "Reload page" }),
    );
    expect(onReload).toHaveBeenCalledTimes(1);

    // Retry re-renders children cleanly once transient failure resolves
    shouldThrow = false;
    await user.click(within(alert).getByRole("button", { name: "Retry" }));
    expect(
      screen.getByRole("heading", { name: "Recovered lazy view" }),
    ).toBeInTheDocument();

    // Changing resetKey clears a failed boundary automatically and headingLevel={1} renders <h1>
    shouldThrow = true;
    rerender(
      <ChunkErrorBoundary
        resetKey="route-b"
        label="daily review"
        headingLevel={1}
        onReload={onReload}
      >
        <FlakyView />
      </ChunkErrorBoundary>,
    );
    const h1Alert = screen.getByRole("alert");
    expect(
      within(h1Alert).getByRole("heading", {
        name: "Unable to load daily review",
        level: 1,
      }),
    ).toBeInTheDocument();

    shouldThrow = false;
    rerender(
      <ChunkErrorBoundary
        resetKey="route-c"
        label="daily review"
        headingLevel={1}
        onReload={onReload}
      >
        <FlakyView />
      </ChunkErrorBoundary>,
    );
    expect(
      screen.getByRole("heading", { name: "Recovered lazy view" }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();

    // Non-Error throws are guarded safely
    warnSpy.mockClear();
    function StringThrowView(): never {
      throw "non-error-failure";
    }
    rerender(
      <ChunkErrorBoundary resetKey="string-err" label="unknown view">
        <StringThrowView />
      </ChunkErrorBoundary>,
    );
    expect(warnSpy).toHaveBeenCalledWith(
      'Unable to load view chunk "unknown view"',
      "UnknownError",
    );
    expect(errorSpy).toHaveBeenCalled();
  });

  it("genuinely re-invokes a rejecting retryableLazy import on Retry and caches once resolved", async () => {
    const user = userEvent.setup();
    vi.spyOn(console, "error").mockImplementation(() => {});
    const warnSpy = vi.spyOn(console, "warn").mockImplementation(() => {});

    const factory = vi
      .fn<() => Promise<{ default: () => React.JSX.Element }>>()
      .mockRejectedValueOnce(
        new TypeError("Failed to fetch dynamically imported module"),
      )
      .mockResolvedValueOnce({
        default: function RecoveredChunk() {
          return <h2>Loaded chunk after retry</h2>;
        },
      });
    const LazyView = retryableLazy(factory);

    const { rerender } = render(
      <ChunkErrorBoundary label="retryable chunk" headingLevel={1}>
        <Suspense fallback={<p role="status">Loading…</p>}>
          <LazyView />
        </Suspense>
      </ChunkErrorBoundary>,
    );

    const alert = await screen.findByRole("alert");
    expect(
      within(alert).getByRole("heading", {
        name: "Unable to load retryable chunk",
        level: 1,
      }),
    ).toBeInTheDocument();
    expect(factory).toHaveBeenCalledTimes(1);
    expect(warnSpy).toHaveBeenCalledWith(
      'Unable to load view chunk "retryable chunk"',
      "TypeError",
    );

    // Clicking Retry creates a fresh React.lazy wrapper and genuinely re-invokes factory()
    await user.click(within(alert).getByRole("button", { name: "Retry" }));
    expect(
      await screen.findByRole("heading", {
        name: "Loaded chunk after retry",
        level: 2,
      }),
    ).toBeInTheDocument();
    expect(factory).toHaveBeenCalledTimes(2);
    expect(screen.queryByRole("alert")).toBeNull();

    // Subsequent re-renders reuse the cached lazy component without re-invoking factory()
    rerender(
      <ChunkErrorBoundary label="retryable chunk" headingLevel={1}>
        <Suspense fallback={<p role="status">Loading…</p>}>
          <LazyView />
        </Suspense>
      </ChunkErrorBoundary>,
    );
    expect(
      screen.getByRole("heading", { name: "Loaded chunk after retry" }),
    ).toBeInTheDocument();
    expect(factory).toHaveBeenCalledTimes(2);
  });

  it("does not loop infinitely when a retryableLazy import rejects persistently", async () => {
    vi.spyOn(console, "error").mockImplementation(() => {});
    vi.spyOn(console, "warn").mockImplementation(() => {});

    const factory = vi
      .fn<() => Promise<{ default: () => React.JSX.Element }>>()
      .mockRejectedValue(new TypeError("Offline network error"));
    const LazyView = retryableLazy(factory);

    render(
      <ChunkErrorBoundary label="offline view">
        <Suspense fallback={<p role="status">Loading…</p>}>
          <LazyView />
        </Suspense>
      </ChunkErrorBoundary>,
    );

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Unable to load offline view",
    );
    expect(factory).toHaveBeenCalledTimes(1);
  });

  it("re-invokes a rejecting retryableLazy import when unmounted and remounted (navigate away and back)", async () => {
    vi.spyOn(console, "error").mockImplementation(() => {});
    vi.spyOn(console, "warn").mockImplementation(() => {});

    const factory = vi
      .fn<() => Promise<{ default: () => React.JSX.Element }>>()
      .mockRejectedValueOnce(new Error("Offline chunk fetch"))
      .mockResolvedValueOnce({
        default: function ReturnedChunk() {
          return <h2>Loaded after returning</h2>;
        },
      });
    const LazyView = retryableLazy(factory);

    const { rerender } = render(
      <ChunkErrorBoundary key="route-1" label="remote view">
        <Suspense fallback={<p role="status">Loading…</p>}>
          <LazyView />
        </Suspense>
      </ChunkErrorBoundary>,
    );

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Unable to load remote view",
    );
    expect(factory).toHaveBeenCalledTimes(1);

    // Navigate away (unmount), then navigate back (remount with fresh boundary)
    rerender(<p>Other route</p>);
    rerender(
      <ChunkErrorBoundary key="route-2" label="remote view">
        <Suspense fallback={<p role="status">Loading…</p>}>
          <LazyView />
        </Suspense>
      </ChunkErrorBoundary>,
    );

    expect(
      await screen.findByRole("heading", { name: "Loaded after returning" }),
    ).toBeInTheDocument();
    expect(factory).toHaveBeenCalledTimes(2);
  });

  it("recovers from a rejecting retryableLazy import when resetKey changes on a mounted boundary (including unmount-while-pending)", async () => {
    vi.spyOn(console, "error").mockImplementation(() => {});
    vi.spyOn(console, "warn").mockImplementation(() => {});

    let rejectFirst!: (reason: Error) => void;
    const firstPromise = new Promise<{ default: () => React.JSX.Element }>(
      (_resolve, reject) => {
        rejectFirst = reject;
      },
    );
    const factory = vi
      .fn<() => Promise<{ default: () => React.JSX.Element }>>()
      .mockReturnValueOnce(firstPromise)
      .mockResolvedValueOnce({
        default: function RecoveredAfterResetKey() {
          return <h2>Recovered via resetKey</h2>;
        },
      });
    const LazySubView = retryableLazy(factory);

    const { rerender } = render(
      <ChunkErrorBoundary resetKey="tab-a" label="gradebook view">
        <Suspense fallback={<p role="status">Loading…</p>}>
          <LazySubView />
        </Suspense>
      </ChunkErrorBoundary>,
    );
    expect(factory).toHaveBeenCalledTimes(1);

    // Unmount LazySubView while its import is still pending, then reject the orphaned promise
    rerender(
      <ChunkErrorBoundary resetKey="tab-other" label="gradebook view">
        <p>Other subview</p>
      </ChunkErrorBoundary>,
    );
    rejectFirst(new Error("Timed out after unmount"));
    await firstPromise.catch(() => undefined);

    // Re-mounting under a new resetKey on the same mounted boundary retries cleanly
    rerender(
      <ChunkErrorBoundary resetKey="tab-b" label="gradebook view">
        <Suspense fallback={<p role="status">Loading…</p>}>
          <LazySubView />
        </Suspense>
      </ChunkErrorBoundary>,
    );
    expect(
      await screen.findByRole("heading", { name: "Recovered via resetKey" }),
    ).toBeInTheDocument();
    expect(factory).toHaveBeenCalledTimes(2);
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("isolates a failing lazy route chunk inside App with headingLevel 1 without white-screening navigation", async () => {
    const user = userEvent.setup();
    vi.spyOn(console, "error").mockImplementation(() => {});
    vi.spyOn(console, "warn").mockImplementation(() => {});

    vi.resetModules();
    vi.doMock("./InstructorReview", () => ({
      InstructorReview: () => {
        throw new Error("Loading chunk InstructorReview failed");
      },
    }));

    try {
      const [{ default: FreshApp }, { api: freshApi }] = await Promise.all([
        import("../App"),
        import("../api"),
      ]);
      vi.spyOn(freshApi, "session").mockResolvedValue({
        user: { id: "reviewer-1", email: "rev@example.org", is_guest: false },
        csrf_token: "token",
        can_review: true,
      });
      vi.spyOn(freshApi, "courses").mockResolvedValue([]);
      vi.spyOn(freshApi, "sources").mockResolvedValue([]);
      vi.spyOn(freshApi, "curriculum").mockResolvedValue({
        schema_version: "1.0",
        description: "Test map",
        nodes: [],
        pathways: [],
        alignment_maps: [],
      });
      vi.spyOn(freshApi, "enrollments").mockResolvedValue([]);
      vi.spyOn(freshApi, "bookmarks").mockResolvedValue([]);

      window.location.hash = "/instructor";
      render(<FreshApp />);

      const alert = await screen.findByRole("alert", {}, { timeout: 5000 });
      expect(
        within(alert).getByRole("heading", {
          name: "Unable to load instructor review",
          level: 1,
        }),
      ).toBeInTheDocument();
      expect(
        within(alert).getByRole("button", { name: "Retry" }),
      ).toBeInTheDocument();
      expect(
        within(alert).getByRole("button", { name: "Reload page" }),
      ).toBeInTheDocument();

      // Sidebar navigation remains alive and navigating away resets the error boundary
      await user.click(screen.getByRole("link", { name: "Course catalog" }));
      expect(
        await screen.findByRole("heading", { name: "Course catalog" }),
      ).toBeInTheDocument();
      expect(screen.queryByRole("alert")).toBeNull();
    } finally {
      vi.doUnmock("./InstructorReview");
      vi.resetModules();
    }
  });
});
