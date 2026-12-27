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
    vi.spyOn(console, "error").mockImplementation(() => {});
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

  it("recovers from a rejecting retryableLazy import when resetKey round-trips tab-a -> tab-other -> tab-a (both caught-error and unmount-while-pending)", async () => {
    vi.spyOn(console, "error").mockImplementation(() => {});
    vi.spyOn(console, "warn").mockImplementation(() => {});

    // 1. Caught rejection on tab-a -> switch to tab-other -> return to tab-a retries cleanly
    const caughtFactory = vi
      .fn<() => Promise<{ default: () => React.JSX.Element }>>()
      .mockRejectedValueOnce(new Error("Transient offline failure"))
      .mockResolvedValueOnce({
        default: function RecoveredAfterCaughtRoundTrip() {
          return <h2>Recovered after caught round-trip</h2>;
        },
      });
    const LazyCaughtView = retryableLazy(caughtFactory);

    const { rerender, unmount } = render(
      <ChunkErrorBoundary resetKey="tab-a" label="gradebook view">
        <Suspense fallback={<p role="status">Loading…</p>}>
          <LazyCaughtView />
        </Suspense>
      </ChunkErrorBoundary>,
    );
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Unable to load gradebook view",
    );
    expect(caughtFactory).toHaveBeenCalledTimes(1);

    rerender(
      <ChunkErrorBoundary resetKey="tab-other" label="gradebook view">
        <p>Other subview</p>
      </ChunkErrorBoundary>,
    );
    expect(screen.getByText("Other subview")).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();

    rerender(
      <ChunkErrorBoundary resetKey="tab-a" label="gradebook view">
        <Suspense fallback={<p role="status">Loading…</p>}>
          <LazyCaughtView />
        </Suspense>
      </ChunkErrorBoundary>,
    );
    expect(
      await screen.findByRole("heading", {
        name: "Recovered after caught round-trip",
      }),
    ).toBeInTheDocument();
    expect(caughtFactory).toHaveBeenCalledTimes(2);
    expect(screen.queryByRole("alert")).toBeNull();
    unmount();

    // 2. Unmount-while-pending on tab-a -> reject orphaned import -> return to tab-a retries cleanly
    let rejectFirst!: (reason: Error) => void;
    const firstPromise = new Promise<{ default: () => React.JSX.Element }>(
      (_resolve, reject) => {
        rejectFirst = reject;
      },
    );
    const pendingFactory = vi
      .fn<() => Promise<{ default: () => React.JSX.Element }>>()
      .mockReturnValueOnce(firstPromise)
      .mockResolvedValueOnce({
        default: function RecoveredAfterPendingRoundTrip() {
          return <h2>Recovered via pending round-trip</h2>;
        },
      });
    const LazyPendingView = retryableLazy(pendingFactory);

    const pendingRender = render(
      <ChunkErrorBoundary resetKey="tab-a" label="gradebook view">
        <Suspense fallback={<p role="status">Loading…</p>}>
          <LazyPendingView />
        </Suspense>
      </ChunkErrorBoundary>,
    );
    expect(pendingFactory).toHaveBeenCalledTimes(1);

    pendingRender.rerender(
      <ChunkErrorBoundary resetKey="tab-other" label="gradebook view">
        <p>Other subview</p>
      </ChunkErrorBoundary>,
    );
    rejectFirst(new Error("Timed out after unmount"));
    await firstPromise.catch(() => undefined);

    pendingRender.rerender(
      <ChunkErrorBoundary resetKey="tab-a" label="gradebook view">
        <Suspense fallback={<p role="status">Loading…</p>}>
          <LazyPendingView />
        </Suspense>
      </ChunkErrorBoundary>,
    );
    expect(
      await screen.findByRole("heading", {
        name: "Recovered via pending round-trip",
      }),
    ).toBeInTheDocument();
    expect(pendingFactory).toHaveBeenCalledTimes(2);
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("isolates sibling ChunkErrorBoundary retries and prevents duplicate fetches when two boundaries share a retryableLazy component", async () => {
    const user = userEvent.setup();
    vi.spyOn(console, "error").mockImplementation(() => {});
    vi.spyOn(console, "warn").mockImplementation(() => {});

    // 1. Independent sibling boundaries: retrying B does not re-invoke failed lazy A
    const factoryA = vi
      .fn<() => Promise<{ default: () => React.JSX.Element }>>()
      .mockRejectedValue(new Error("Chunk A offline"));
    const factoryB = vi
      .fn<() => Promise<{ default: () => React.JSX.Element }>>()
      .mockRejectedValueOnce(new Error("Chunk B offline"))
      .mockResolvedValueOnce({
        default: function RecoveredB() {
          return <h2>Sibling B recovered</h2>;
        },
      });
    const LazyA = retryableLazy(factoryA);
    const LazyB = retryableLazy(factoryB);

    const siblingRender = render(
      <div>
        <ChunkErrorBoundary label="pane A">
          <Suspense fallback={<p>Loading A…</p>}>
            <LazyA />
          </Suspense>
        </ChunkErrorBoundary>
        <ChunkErrorBoundary label="pane B">
          <Suspense fallback={<p>Loading B…</p>}>
            <LazyB />
          </Suspense>
        </ChunkErrorBoundary>
      </div>,
    );

    const alerts = await screen.findAllByRole("alert");
    expect(alerts).toHaveLength(2);
    expect(factoryA).toHaveBeenCalledTimes(1);
    expect(factoryB).toHaveBeenCalledTimes(1);

    await user.click(within(alerts[1]).getByRole("button", { name: "Retry" }));
    expect(
      await screen.findByRole("heading", { name: "Sibling B recovered" }),
    ).toBeInTheDocument();
    expect(factoryB).toHaveBeenCalledTimes(2);
    expect(factoryA).toHaveBeenCalledTimes(1);
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Unable to load pane A",
    );
    siblingRender.unmount();

    // 2. Shared retryableLazy concurrently mounted under two boundaries fails once without ping-ponging, then recovers on Retry
    const sharedFactory = vi
      .fn<() => Promise<{ default: () => React.JSX.Element }>>()
      .mockRejectedValueOnce(new Error("Shared math chunk offline"))
      .mockResolvedValueOnce({
        default: function SharedLoaded() {
          return <h2>Shared chunk loaded</h2>;
        },
      });
    const SharedLazy = retryableLazy(sharedFactory);

    render(
      <div>
        <ChunkErrorBoundary label="shared pane 1">
          <Suspense fallback={<p>Loading 1…</p>}>
            <SharedLazy />
          </Suspense>
        </ChunkErrorBoundary>
        <ChunkErrorBoundary label="shared pane 2">
          <Suspense fallback={<p>Loading 2…</p>}>
            <SharedLazy />
          </Suspense>
        </ChunkErrorBoundary>
      </div>,
    );

    const sharedAlerts = await screen.findAllByRole("alert");
    expect(sharedAlerts).toHaveLength(2);
    expect(sharedFactory).toHaveBeenCalledTimes(1);

    // Retrying pane 2 loads the shared chunk once; retrying pane 1 then reuses the resolved cache
    await user.click(
      within(sharedAlerts[1]).getByRole("button", { name: "Retry" }),
    );
    expect(
      await screen.findByRole("heading", { name: "Shared chunk loaded" }),
    ).toBeInTheDocument();
    expect(sharedFactory).toHaveBeenCalledTimes(2);

    await user.click(
      within(screen.getByRole("alert")).getByRole("button", { name: "Retry" }),
    );
    expect(
      await screen.findAllByRole("heading", { name: "Shared chunk loaded" }),
    ).toHaveLength(2);
    expect(sharedFactory).toHaveBeenCalledTimes(2);
  });

  it("recovers MarkdownReader via shared LazyMathMarkdown when the MathMarkdown chunk fails transiently", async () => {
    const user = userEvent.setup();
    vi.spyOn(console, "error").mockImplementation(() => {});
    vi.spyOn(console, "warn").mockImplementation(() => {});

    let loadAttempt = 0;
    vi.resetModules();
    vi.doMock("./MathMarkdown", () => {
      loadAttempt += 1;
      if (loadAttempt === 1) {
        throw new TypeError("Failed to fetch MathMarkdown chunk");
      }
      return {
        default: function MockMathMarkdown({ children }: { children: string }) {
          return <div data-testid="mock-math-markdown">{children}</div>;
        },
      };
    });

    try {
      const [{ MarkdownReader }, { ChunkErrorBoundary: FreshBoundary }] =
        await Promise.all([
          import("./MarkdownReader"),
          import("./ChunkErrorBoundary"),
        ]);

      render(
        <FreshBoundary label="math reader">
          <MarkdownReader>{"Inline math $E = mc^2$"}</MarkdownReader>
        </FreshBoundary>,
      );

      const alert = await screen.findByRole("alert");
      expect(alert).toHaveTextContent("Unable to load math reader");
      expect(loadAttempt).toBe(1);

      await user.click(within(alert).getByRole("button", { name: "Retry" }));
      expect(await screen.findByTestId("mock-math-markdown")).toHaveTextContent(
        "Inline math $E = mc^2$",
      );
      expect(loadAttempt).toBe(2);
    } finally {
      vi.doUnmock("./MathMarkdown");
      vi.resetModules();
    }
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
